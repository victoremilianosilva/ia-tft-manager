<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3689**
- Achados: **310**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 6 | LOW: 304

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **458**
- Avisos dentro do trecho de ações ativas auditado: **0**
- Avisos fora do limite de ações ativas: **458**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

### Geometria e proteção de posicionamento

| Jogador | Snapshots | Orientação validada | Orientação inconclusiva | Revisões estruturais | Proteção de carry | Ameaçados | Sem ameaça no mapa | Ameaça inconclusiva |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | 72 | 0 | 0 | 0 | 0 | 0 | 336 |
| Jogador 2 | 95 | 95 | 0 | 0 | 0 | 0 | 0 | 473 |
| Jogador 3 | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 353 |
| Jogador 4 | 62 | 62 | 0 | 0 | 0 | 0 | 0 | 276 |
| Jogador 5 | 81 | 81 | 0 | 0 | 0 | 0 | 0 | 388 |
| Jogador 6 | 121 | 121 | 0 | 0 | 0 | 0 | 0 | 640 |
| Jogador 7 | 122 | 122 | 0 | 0 | 0 | 0 | 0 | 648 |
| Jogador 8 | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 317 |

As revisões de carry usam apenas vizinhança local de unidades aliadas. Sem alcance e ameaças inimigas no snapshot, a conclusão tática permanece inconclusiva.

## Metadados da sessão

- Match ID: 6b106837-db48-4e13-94cd-32ea0c3fbafd
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: 577976d22ec12633b564279b9cf74e3b9198663adef65f85d41509ad8979a005
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v9 v9 | numeric ['agent', 7960] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3559 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2722**
- Entradas posteriores à eliminação ignoradas: **967**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 146 | 6 | 0 | 0 | 18 | 0 | 0 | sim | 0 |
| Jogador 6 | 381 | 7 | 0 | 0 | 14 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 386 | 7 | 0 | 9 | 21 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 46 | 21 | 13 | 0 | 0 | 0 | 10 | 0.0002 | 0 | 0/63 |
- Jogador 1 — ações por estratégia: None::BUY: 21, None::ITEM: 2, None::MOVE_BENCH: 10, None::SELL: 13
- Jogador 1 — warnings de posicionamento: ativos=0, fora da janela=35, repetidos=0, não processados pelo limite=28 (outside_active_action_window: 35).
- Jogador 1 — recompensas por ação: BUY: média -0.0009 (n=21), ITEM: média 0.0000 (n=2), MOVE_BENCH: média 0.0030 (n=10), SELL: média 0.0000 (n=13)
| Jogador 2 | 62 | 17 | 12 | 0 | 0 | 0 | 25 | -0.0003 | 0 | 0/70 |
- Jogador 2 — ações por estratégia: None::BUY: 17, None::ITEM: 8, None::MOVE_BENCH: 25, None::SELL: 12
- Jogador 2 — warnings de posicionamento: ativos=0, fora da janela=56, repetidos=0, não processados pelo limite=14 (outside_active_action_window: 56).
- Jogador 2 — recompensas por ação: BUY: média -0.0006 (n=17), ITEM: média 0.0000 (n=8), MOVE_BENCH: média -0.0004 (n=25), SELL: média 0.0000 (n=12)
| Jogador 3 | 48 | 20 | 11 | 0 | 0 | 3 | 11 | 0.0000 | 0 | 0/60 |
- Jogador 3 — ações por estratégia: None::BUY: 20, None::ITEM: 3, None::MOVE_BENCH: 11, None::PASS: 3, None::SELL: 11
- Jogador 3 — warnings de posicionamento: ativos=0, fora da janela=36, repetidos=0, não processados pelo limite=24 (outside_active_action_window: 36).
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=20), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=11), PASS: média 0.0000 (n=3), SELL: média 0.0000 (n=11)
| Jogador 4 | 40 | 18 | 7 | 0 | 0 | 0 | 15 | -0.0003 | 0 | 0/44 |
- Jogador 4 — ações por estratégia: None::BUY: 18, None::MOVE_BENCH: 15, None::SELL: 7
- Jogador 4 — warnings de posicionamento: ativos=0, fora da janela=8, repetidos=0, não processados pelo limite=36 (outside_active_action_window: 8).
- Jogador 4 — recompensas por ação: BUY: média -0.0011 (n=18), MOVE_BENCH: média 0.0007 (n=15), SELL: média 0.0000 (n=7)
| Jogador 5 | 52 | 15 | 6 | 0 | 0 | 0 | 23 | 0.0010 | 0 | 0/51 |
- Jogador 5 — ações por estratégia: None::BUY: 15, None::ITEM: 8, None::MOVE_BENCH: 23, None::SELL: 6
- Jogador 5 — warnings de posicionamento: ativos=0, fora da janela=29, repetidos=0, não processados pelo limite=22 (outside_active_action_window: 29).
- Jogador 5 — recompensas por ação: BUY: média 0.0020 (n=15), ITEM: média 0.0013 (n=8), MOVE_BENCH: média 0.0004 (n=23), SELL: média 0.0000 (n=6)
| Jogador 6 | 80 | 14 | 7 | 0 | 0 | 1 | 45 | 0.0008 | 0 | 0/54 |
- Jogador 6 — ações por estratégia: None::BUY: 14, None::ITEM: 11, None::MOVE_BENCH: 45, None::OTHER: 2, None::PASS: 1, None::SELL: 7
- Jogador 6 — warnings de posicionamento: ativos=0, fora da janela=54, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 54).
- Jogador 6 — recompensas por ação: BUY: média -0.0007 (n=14), ITEM: média 0.0018 (n=11), MOVE_BENCH: média 0.0016 (n=45), OTHER: média -0.0100 (n=2), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=7)
| Jogador 7 | 75 | 21 | 12 | 0 | 0 | 3 | 29 | 0.0003 | 0 | 0/77 |
- Jogador 7 — ações por estratégia: None::BUY: 21, None::ITEM: 10, None::MOVE_BENCH: 29, None::PASS: 3, None::SELL: 12
- Jogador 7 — warnings de posicionamento: ativos=0, fora da janela=77, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 77).
- Jogador 7 — recompensas por ação: BUY: média -0.0009 (n=21), ITEM: média 0.0000 (n=10), MOVE_BENCH: média 0.0017 (n=29), PASS: média -0.0033 (n=3), SELL: média 0.0000 (n=12)
| Jogador 8 | 44 | 14 | 9 | 0 | 0 | 0 | 20 | 0.0009 | 0 | 0/39 |
- Jogador 8 — ações por estratégia: None::BUY: 14, None::ITEM: 1, None::MOVE_BENCH: 20, None::SELL: 9
- Jogador 8 — warnings de posicionamento: ativos=0, fora da janela=9, repetidos=0, não processados pelo limite=30 (outside_active_action_window: 9).
- Jogador 8 — recompensas por ação: BUY: média -0.0014 (n=14), ITEM: média 0.0000 (n=1), MOVE_BENCH: média 0.0030 (n=20), SELL: média 0.0000 (n=9)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | 1-1 | 20:13:58 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 20:14:03 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-2 | 20:14:13 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 20:14:18 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 20:14:28 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 20:14:33 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 20:14:42 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 20:14:47 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 20:15:00 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 20:15:04 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 20:15:14 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 20:15:20 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 20:15:30 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 8 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 2-4 | 20:15:39 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 2-4 | 20:15:44 | MOVE Bench -> Board: Varus (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 20:15:54 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 1 | 2-5 | 20:15:58 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Rubrivirim (i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 20:16:10 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 20:16:15 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kog'Maw (i:6.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 20:16:26 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Varus (i:2.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 20:16:31 | MOVE Bench -> Board: Varus (i:2.0) <-> Caitlyn (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 20:16:41 | VENDEU: Karma (i:2.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 20:16:46 | COMPROU: Ezreal (Custo 4 \| i:8.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 20:16:55 | VENDEU: Rubrivirim (i:2.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 20:17:06 | VENDEU: Sejuani (i:4.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 20:17:10 | VENDEU: Caitlyn (i:4.0) | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 20:17:21 | VENDEU: Warwick (i:4.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 20:17:25 | VENDEU: Sejuani (i:4.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 20:17:36 | VENDEU: Grompe (i:4.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 20:17:41 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Varus (i:2.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 20:17:52 | VENDEU: Diana (i:6.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 20:18:02 | VENDEU: Vi (i:6.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 20:18:07 | VENDEU: Ezreal (i:8.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 20:18:18 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 20:18:23 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Vazio | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 20:18:34 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 20:18:38 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 20:18:49 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 20:18:59 | COMPROU: Malphite (Custo 4 \| i:8.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 20:19:04 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Malphite (i:8.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 20:19:15 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 20:19:24 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 20:19:28 | VENDEU: Shen (i:4.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 20:19:38 | VENDEU: Warwick (i:4.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 20:19:47 | VENDEU: Rengar (i:6.0) | None | — | 203 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 20:19:51 | MOVE Bench -> Board: Malphite (i:8.0) <-> Varus (i:2.0) | None | — | 203 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 1-1 | 20:13:58 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 20:14:03 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-2 | 20:14:13 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 20:14:18 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 20:14:28 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 20:14:33 | MOVE Bench -> Board: Yunara (i:4.0) <-> Leona (i:2.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 1-4 | 20:14:42 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 20:14:47 | MOVE Bench -> Board: Vi (i:6.0) <-> Yunara (i:4.0) | None | — | 3 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 2-1 | 20:15:00 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 20:15:04 | MOVE Bench -> Board: Yunara (i:4.0) <-> Vi (i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-2 | 20:15:14 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 20:15:20 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 20:15:30 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 20:15:39 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 20:15:44 | MOVE Bench -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 20:15:54 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 27 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 2-5 | 20:15:58 | MOVE Bench -> Board: Shen (i:4.0) <-> Vazio | None | — | 27 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 20:16:10 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 20:16:15 | MOVE Bench -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 20:16:26 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 20:16:31 | MOVE Bench -> Board: Kayle (i:4.0) <-> Vi (i:6.0) | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 20:16:41 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 20:16:46 | MOVE Bench -> Board: Vi (i:6.0) <-> Yunara (i:4.0) | None | — | 50 | 4 | — | — | 0.0100 |  |
| Jogador 2 | 3-2 | 20:16:55 | VENDEU: Yorick (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 20:17:06 | VENDEU: Leona (i:2.0) | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 20:17:10 | MOVE Bench -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 20:17:21 | VENDEU: Kayle (i:4.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 20:17:25 | MOVE Bench -> Board: Teemo (i:4.0) <-> Vi (i:6.0) | None | — | 88 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-5 | 20:17:36 | VENDEU: Kha'Zix (i:6.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 20:17:41 | VENDEU: Master Yi (i:6.0) | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 20:17:52 | VENDEU: Vi (i:6.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 20:18:02 | VENDEU: Rengar (i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 20:18:07 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Teemo (i:4.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 20:18:18 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 20:18:23 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Vazio | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 20:18:34 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 20:18:38 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 20:18:49 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 20:18:59 | MOVE Bench -> Board: Teemo (i:4.0) <-> Tristana (i:6.0) | None | — | 172 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-4 | 20:19:04 | MOVE Bench -> Board: Tristana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 20:19:15 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Teemo (i:4.0) | None | — | 183 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 20:19:24 | MOVE Bench -> Board: Teemo (i:4.0) <-> Tristana (i:6.0) | None | — | 194 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-6 | 20:19:28 | MOVE Bench -> Board: Tristana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 20:19:38 | VENDEU: Teemo (i:4.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 20:19:47 | VENDEU: Kog'Maw (i:6.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 20:19:51 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Teemo (i:4.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 20:19:59 | VENDEU: Teemo (i:4.0) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 20:20:05 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Tristana (i:6.0) | None | — | 235 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 5-3 | 20:20:14 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 243 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 20:20:17 | MOVE Bench -> Board: Ahri (i:8.0) <-> Tristana (i:6.0) | None | — | 243 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 5-4 | 20:20:23 | VENDEU: Tristana (i:6.0) | None | — | 257 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 20:20:27 | EQUIP_FROM_INVENTORY: TFT_Item_BrambleVest -> Ahri (i:8.0) (tabuleiro slot 7) | None | — | 257 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 20:20:34 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 20:20:37 | MOVE Bench -> Board: Azir (i:6.0) <-> Ahri (i:8.0) | None | — | 264 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 5-5 | 20:20:40 | MOVE Bench -> Board: Ahri (i:8.0) <-> Mamãe Bicuda (i:6.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 20:20:46 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 278 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 20:20:49 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Azir (i:6.0) | None | — | 278 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-7 | 20:20:56 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Azir (i:6.0) (tabuleiro slot 7) | None | — | 289 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 20:21:00 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Azir (i:6.0) | None | — | 289 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 20:21:05 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Shen (i:4.0) | None | — | 300 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 20:21:08 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Shen (i:4.0) | None | — | 300 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 20:21:11 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Shen (i:4.0) | None | — | 300 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 20:13:58 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 20:14:03 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-2 | 20:14:13 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 20:14:18 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 20:14:28 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 20:14:33 | MOVE Bench -> Board: Grompe (i:4.0) <-> Ornn (i:2.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-4 | 20:14:42 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 20:14:47 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 20:15:00 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 20:15:04 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 20:15:14 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-2 | 20:15:20 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 20:15:30 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-4 | 20:15:39 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 20:15:44 | MOVE Bench -> Board: Rammus (i:6.0) <-> Aronguejo (i:4.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 20:15:54 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 3 | 2-5 | 20:15:58 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 20:16:10 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 21 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 2-6 | 20:16:15 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rammus (i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 20:16:26 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 20:16:31 | MOVE Bench -> Board: Rammus (i:6.0) <-> Ornn (i:2.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 20:16:41 | PASSOU TURNO | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 20:16:55 | PASSOU TURNO | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 20:17:06 | VENDEU: Ornn (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 20:17:10 | MOVE Bench -> Board: Yunara (i:4.0) <-> Aronguejo (i:4.0) | None | — | 55 | 4 | — | — | -0.0100 |  |
| Jogador 3 | 3-4 | 20:17:21 | VENDEU: Grompe (i:4.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 20:17:25 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rammus (i:6.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 20:17:36 | VENDEU: Sejuani (i:4.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 20:17:41 | VENDEU: Caitlyn (i:4.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 20:17:52 | VENDEU: Vi (i:6.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 20:18:02 | VENDEU: Rengar (i:6.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 20:18:07 | VENDEU: Tristana (i:6.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 20:18:18 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 20:18:23 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 20:18:34 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 20:18:38 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_ChainVest -> Yunara (i:4.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 20:18:49 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 20:18:59 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 20:19:04 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Kog'Maw (i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 20:19:15 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 20:19:24 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 20:19:28 | VENDEU: Elise (i:4.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 20:19:38 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 168 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-1 | 20:19:47 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 20:19:51 | VENDEU: Tristana (i:6.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 20:19:59 | VENDEU: Cassiopeia (i:6.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 20:20:05 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_BFSword -> Rengar (i:6.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 20:20:14 | PASSOU TURNO | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 20:13:58 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 20:14:03 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-2 | 20:14:13 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 20:14:18 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 20:14:28 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 20:14:33 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 20:14:42 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 20:14:47 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 2-1 | 20:15:00 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 20:15:04 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 20:15:14 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 20:15:20 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 20:15:30 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 8 | 0 | — | — | -0.0200 |  |
| Jogador 4 | 2-4 | 20:15:39 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 20:15:44 | MOVE Bench -> Board: Grompe (i:4.0) <-> Camille (i:2.0) | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-5 | 20:15:54 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 20:15:58 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 20:16:10 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Camille (i:2.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 20:16:15 | MOVE Bench -> Board: Camille (i:2.0) <-> Grompe (i:4.0) | None | — | 22 | 1 | — | — | 0.0100 |  |
| Jogador 4 | 2-7 | 20:16:26 | MOVE Bench -> Board: Grompe (i:4.0) <-> Mamãe Bicuda (i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 20:16:31 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Camille (i:2.0) | None | — | 29 | 2 | — | — | -0.0100 |  |
| Jogador 4 | 3-1 | 20:16:41 | MOVE Bench -> Board: Camille (i:2.0) <-> Grompe (i:4.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 20:16:46 | MOVE Bench -> Board: Grompe (i:4.0) <-> Teemo (i:4.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 20:16:55 | VENDEU: Akali (i:2.0) | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 20:17:06 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 20:17:10 | MOVE Bench -> Board: Teemo (i:4.0) <-> Mamãe Bicuda (i:6.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 20:17:21 | VENDEU: Ornn (i:2.0) | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 20:17:25 | VENDEU: Veigar (i:2.0) | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 20:17:36 | VENDEU: Yunara (i:4.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 20:17:41 | VENDEU: Elise (i:4.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 20:17:52 | VENDEU: LeBlanc (i:4.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 20:18:02 | VENDEU: Krugue (i:6.0) | None | — | 107 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 20:18:07 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Camille (i:2.0) | None | — | 107 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 20:18:18 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 20:18:23 | MOVE Bench -> Board: Yunara (i:4.0) <-> Vazio | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 20:18:34 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 20:18:38 | MOVE Bench -> Board: Camille (i:2.0) <-> Teemo (i:4.0) | None | — | 125 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-3 | 20:18:49 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 20:18:59 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 146 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-4 | 20:19:04 | MOVE Bench -> Board: Teemo (i:4.0) <-> Mamãe Bicuda (i:6.0) | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 20:13:58 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 20:14:03 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-2 | 20:14:13 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 20:14:18 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 20:14:28 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 20:14:33 | MOVE Bench -> Board: Kayle (i:4.0) <-> Elise (i:4.0) | None | — | 1 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-4 | 20:14:42 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 20:14:47 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Kayle (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 20:15:00 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 20:15:04 | MOVE Bench -> Board: Kayle (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 20:15:14 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 2-2 | 20:15:20 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Elise (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 20:15:30 | MOVE Bench -> Board: Elise (i:4.0) <-> Kayle (i:4.0) | None | — | 14 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 2-4 | 20:15:39 | MOVE Bench -> Board: Kayle (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 20:15:44 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Elise (i:4.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 20:15:54 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 26 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 20:15:58 | MOVE Bench -> Board: Tristana (i:6.0) <-> Vazio | None | — | 26 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 20:16:10 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 20:16:15 | MOVE Bench -> Board: Elise (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 20:16:26 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Kayle (i:4.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 20:16:31 | MOVE Bench -> Board: Kayle (i:4.0) <-> Elise (i:4.0) | None | — | 41 | 3 | — | — | -0.0100 |  |
| Jogador 5 | 3-1 | 20:16:41 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 50 | 4 | — | — | 0.0100 |  |
| Jogador 5 | 3-1 | 20:16:46 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Kayle (i:4.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 20:16:55 | VENDEU: Camille (i:2.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 20:17:06 | VENDEU: Elise (i:8.0) | None | — | 77 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 20:17:10 | MOVE Bench -> Board: Kayle (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 77 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 20:17:21 | VENDEU: Cassiopeia (i:6.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 20:17:25 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Cascalho (i:2.0) | None | — | 91 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-5 | 20:17:36 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 100 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 20:17:41 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Cascalho (i:2.0) | None | — | 100 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-6 | 20:17:52 | VENDEU: Cascalho (i:2.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 20:18:02 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Lobo Trevoguari (i:4.0) (tabuleiro slot 7) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 20:18:07 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Tristana (i:6.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 20:18:18 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 20:18:23 | MOVE Bench -> Board: Soraka (i:8.0) <-> Vazio | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 20:18:34 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 20:18:38 | MOVE Bench -> Board: Azir (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 139 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 4-3 | 20:18:49 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 20:18:59 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 158 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-4 | 20:19:04 | MOVE Bench -> Board: Shen (i:4.0) <-> Vazio | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 20:19:15 | MOVE Bench -> Board: Lobo Trevoguari (i:8.0) <-> Azir (i:6.0) | None | — | 168 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-6 | 20:19:24 | MOVE Bench -> Board: Azir (i:6.0) <-> Soraka (i:8.0) | None | — | 179 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-6 | 20:19:28 | MOVE Bench -> Board: Soraka (i:8.0) <-> Lobo Trevoguari (i:8.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 20:19:38 | VENDEU: Lobo Trevoguari (i:8.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 20:19:47 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Soraka (i:8.0) (tabuleiro slot 7) | None | — | 204 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 5-1 | 20:19:51 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_RecurveBow -> Soraka (i:8.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 20:19:59 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 20:20:05 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Soraka (i:8.0) | None | — | 213 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 5-3 | 20:20:14 | VENDEU: Soraka (i:8.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 20:20:17 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Caitlyn (i:4.0) (tabuleiro slot 7) | None | — | 228 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 5-4 | 20:20:23 | EQUIP_FROM_INVENTORY: TFT_Item_MadredsBloodrazor -> Caitlyn (i:4.0) (tabuleiro slot 7) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 20:20:27 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Tristana (i:6.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 20:13:58 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 20:14:03 | MOVE Bench -> Board: Yunara (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 20:14:13 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 20:14:18 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 20:14:28 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 20:14:33 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Yunara (i:4.0) | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 6 | 1-4 | 20:14:42 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 20:14:47 | MOVE Bench -> Board: Rammus (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 20:15:00 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 20:15:04 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 20:15:14 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 12 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-2 | 20:15:20 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 12 | 0 | — | — | -0.0200 |  |
| Jogador 6 | 2-3 | 20:15:30 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-4 | 20:15:39 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 20:15:44 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 20:15:54 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 20:15:58 | MOVE Bench -> Board: Tristana (i:6.0) <-> Vazio | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 20:16:10 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 20:16:15 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kayle (i:4.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 20:16:26 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 45 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 2-7 | 20:16:31 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 45 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 3-1 | 20:16:41 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kayle (i:4.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 20:16:46 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 58 | 4 | — | — | -0.0100 |  |
| Jogador 6 | 3-2 | 20:16:55 | MOVE Bench -> Board: Rammus (i:6.0) <-> Yunara (i:4.0) | None | — | 72 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-3 | 20:17:06 | MOVE Bench -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 20:17:10 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 20:17:21 | MOVE Bench -> Board: Rammus (i:6.0) <-> Yunara (i:4.0) | None | — | 99 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-4 | 20:17:25 | MOVE Bench -> Board: Yunara (i:4.0) <-> Caitlyn (i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 20:17:36 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 20:17:41 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 115 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-6 | 20:17:52 | VENDEU: Vi (i:6.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 20:18:02 | VENDEU: Hecarim (i:6.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 20:18:07 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 148 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-1 | 20:18:18 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 20:18:23 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vazio | None | — | 162 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-2 | 20:18:34 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 172 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-2 | 20:18:38 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 20:18:49 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 183 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-4 | 20:18:59 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 193 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-4 | 20:19:04 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 20:19:15 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 205 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-6 | 20:19:24 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 217 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-6 | 20:19:28 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 217 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-7 | 20:19:38 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 20:19:47 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 240 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-1 | 20:19:51 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 240 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-2 | 20:19:59 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 253 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-2 | 20:20:05 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kayle (i:4.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 20:20:14 | VENDEU: Kayle (i:4.0) | None | — | 265 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 20:20:17 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Caitlyn (i:4.0) | None | — | 265 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-4 | 20:20:23 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 20:20:27 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Caitlyn (i:4.0) | None | — | 272 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-5 | 20:20:34 | VENDEU: Caitlyn (i:4.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 20:20:37 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Kog'Maw (i:6.0) (tabuleiro slot 7) | None | — | 285 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-5 | 20:20:40 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Kog'Maw (i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 20:20:46 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_BFSword -> Kog'Maw (i:6.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 20:20:49 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Tristana (i:6.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 20:20:56 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Tristana (i:6.0) (tabuleiro slot 24) | None | — | 305 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-7 | 20:21:00 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Tristana (i:6.0) | None | — | 305 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 20:21:05 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Yunara (i:4.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 20:21:08 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_TearOfTheGoddess -> Cascalho (i:2.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 20:21:11 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 312 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 20:21:16 | VENDEU: Kha'Zix (i:6.0) | None | — | 325 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 20:21:18 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 20:21:21 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 20:21:28 | VENDEU: Kog'Maw (i:6.0) | None | — | 335 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 20:21:30 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 335 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 20:21:32 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 335 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 20:21:36 | EQUIP_FROM_INVENTORY: TFT_Item_Deathblade -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 345 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 20:21:38 | PASSOU TURNO | None | — | 345 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 20:21:45 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 351 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 20:21:47 | MOVE Bench -> Board: Gnar (i:10.0) <-> Kha'Zix (i:6.0) | None | — | 351 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-6 | 20:21:55 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 20:21:57 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Gnar (i:10.0) | None | — | 359 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-7 | 20:22:02 | EQUIP_FROM_INVENTORY: DA_18_EmblemRapidfire -> Fiddlesticks (i:6.0) (tabuleiro slot 7) | None | — | 370 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-7 | 20:22:05 | MOVE Bench -> Board: Gnar (i:10.0) <-> Kha'Zix (i:6.0) | None | — | 370 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-7 | 20:22:07 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 370 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-1 | 20:22:12 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Gnar (i:10.0) | None | — | 381 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-1 | 20:22:15 | MOVE Bench -> Board: Gnar (i:10.0) <-> Kha'Zix (i:6.0) | None | — | 381 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-1 | 20:22:17 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rammus (i:6.0) | None | — | 381 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 20:13:58 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 20:14:03 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 20:14:13 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 20:14:18 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 20:14:28 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 20:14:33 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 20:14:42 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 20:14:47 | MOVE Bench -> Board: Alistar (i:4.0) <-> Veigar (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 20:15:00 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 2-1 | 20:15:04 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 20:15:14 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 2-2 | 20:15:20 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Alistar (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 20:15:30 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 20:15:39 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 20:15:44 | MOVE Bench -> Board: Alistar (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 7 | 2-5 | 20:15:54 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 20:15:58 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 20:16:10 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cassiopeia (i:6.0) | None | — | 28 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 2-6 | 20:16:15 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Alistar (i:4.0) | None | — | 28 | 2 | — | — | 0.0100 |  |
| Jogador 7 | 2-7 | 20:16:26 | MOVE Bench -> Board: Alistar (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 20:16:31 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cassiopeia (i:6.0) | None | — | 35 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 3-1 | 20:16:41 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Alistar (i:4.0) | None | — | 44 | 3 | — | — | 0.0100 |  |
| Jogador 7 | 3-1 | 20:16:46 | MOVE Bench -> Board: Alistar (i:4.0) <-> Elise (i:4.0) | None | — | 44 | 3 | — | — | 0.0100 |  |
| Jogador 7 | 3-2 | 20:16:55 | VENDEU: Veigar (i:2.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 20:17:06 | VENDEU: Kobuko (i:2.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 20:17:10 | MOVE Bench -> Board: Elise (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 66 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-4 | 20:17:21 | VENDEU: Sejuani (i:4.0) | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 20:17:25 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Rek'Sai (i:2.0) | None | — | 79 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-5 | 20:17:36 | VENDEU: Rek'Sai (i:2.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 20:17:41 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Elise (i:4.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 20:17:52 | VENDEU: Elise (i:4.0) | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 20:18:02 | VENDEU: Fiddlesticks (i:6.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 20:18:07 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Hecarim (i:6.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 20:18:18 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 20:18:23 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 127 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-2 | 20:18:34 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 20:18:38 | MOVE Bench -> Board: Soraka (i:8.0) <-> Kog'Maw (i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 20:18:49 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 20:18:59 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Soraka (i:8.0) | None | — | 156 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-4 | 20:19:04 | MOVE Bench -> Board: Soraka (i:8.0) <-> Sejuani (i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 20:19:15 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 20:19:24 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 20:19:28 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Sejuani (i:4.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 20:19:38 | VENDEU: Sejuani (i:4.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 20:19:47 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 20:19:51 | MOVE Bench -> Board: Rengar (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 20:19:59 | VENDEU: Kog'Maw (i:6.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 20:20:05 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Hecarim (i:6.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 20:20:14 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Hecarim (i:6.0) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 20:20:17 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Alistar (i:4.0) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 20:20:23 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Alistar (i:4.0) | None | — | 248 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 20:20:27 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Alistar (i:4.0) | None | — | 248 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 20:20:34 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Akali (i:2.0) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 20:20:37 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 259 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 20:20:40 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rengar (i:6.0) | None | — | 259 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-6 | 20:20:46 | VENDEU: Rengar (i:6.0) | None | — | 276 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 20:20:49 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 20:20:56 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Azir (i:6.0) (banco slot 0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 20:21:00 | VENDEU: Azir (i:6.0) | None | — | 289 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 20:21:05 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Akali (i:2.0) (tabuleiro slot 21) | None | — | 303 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 20:21:08 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 300 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 20:21:11 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 303 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 20:21:16 | PASSOU TURNO | None | — | 317 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 20:21:28 | PASSOU TURNO | None | — | 331 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-4 | 20:21:36 | PASSOU TURNO | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 20:21:45 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 20:21:47 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Vazio | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 20:21:55 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 366 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 20:21:57 | MOVE Bench -> Board: Diana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 366 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-7 | 20:22:02 | COMPROU: Lillia (Custo 4 \| i:8.0) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 20:22:05 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Diana (i:6.0) (tabuleiro slot 7) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 20:22:07 | MOVE Bench -> Board: Lillia (i:8.0) <-> Krugue (i:6.0) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 20:22:12 | COMPROU: Morgana (Custo 4 \| i:8.0) | None | — | 385 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 20:22:15 | MOVE Bench -> Board: Krugue (i:6.0) <-> Diana (i:6.0) | None | — | 385 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 20:22:17 | MOVE Bench -> Board: Diana (i:6.0) <-> Lillia (i:8.0) | None | — | 385 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 20:13:58 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 20:14:03 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 20:14:13 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 20:14:18 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 20:14:28 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 20:14:33 | MOVE Bench -> Board: Leona (i:2.0) <-> Veigar (i:2.0) | None | — | 4 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 1-4 | 20:14:42 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 20:14:47 | MOVE Bench -> Board: Teemo (i:4.0) <-> Leona (i:2.0) | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-1 | 20:15:00 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 12 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-1 | 20:15:04 | MOVE Bench -> Board: Teemo (i:4.0) <-> Veigar (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 20:15:14 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 20:15:20 | MOVE Bench -> Board: Veigar (i:2.0) <-> Leona (i:2.0) | None | — | 15 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 2-3 | 20:15:30 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 2-4 | 20:15:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 20:15:44 | MOVE Bench -> Board: Yorick (i:2.0) <-> Veigar (i:2.0) | None | — | 25 | 1 | — | — | 0.0100 |  |
| Jogador 8 | 2-5 | 20:15:54 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 29 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 2-5 | 20:15:58 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 20:16:10 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 20:16:15 | MOVE Bench -> Board: Diana (i:6.0) <-> Yorick (i:2.0) | None | — | 34 | 2 | — | — | 0.0100 |  |
| Jogador 8 | 2-7 | 20:16:26 | COMPROU: Lillia (Custo 4 \| i:8.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 8 | 2-7 | 20:16:31 | MOVE Bench -> Board: Yorick (i:2.0) <-> Teemo (i:4.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 20:16:41 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 20:16:46 | MOVE Bench -> Board: Teemo (i:4.0) <-> Diana (i:6.0) | None | — | 44 | 3 | — | — | -0.0100 |  |
| Jogador 8 | 3-2 | 20:16:55 | VENDEU: Veigar (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 20:17:06 | VENDEU: Kha'Zix (i:6.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 20:17:10 | MOVE Bench -> Board: Diana (i:6.0) <-> Yorick (i:2.0) | None | — | 69 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-4 | 20:17:21 | VENDEU: Yorick (i:2.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 20:17:25 | MOVE Bench -> Board: Vi (i:6.0) <-> Teemo (i:4.0) | None | — | 80 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-5 | 20:17:36 | VENDEU: Teemo (i:4.0) | None | — | 92 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 20:17:41 | MOVE Bench -> Board: Lillia (i:8.0) <-> Vi (i:6.0) | None | — | 92 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-6 | 20:17:52 | VENDEU: Vi (i:6.0) | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 20:18:02 | VENDEU: Rubrivira (i:8.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 20:18:07 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Lillia (i:8.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 20:18:18 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 20:18:23 | MOVE Bench -> Board: Sivir (i:8.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 20:18:34 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 20:18:38 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Lillia (i:8.0) | None | — | 134 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 4-3 | 20:18:49 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 20:18:59 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 20:19:04 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 150 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 4-5 | 20:19:15 | VENDEU: Kayle (i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 20:19:24 | VENDEU: Fiddlesticks (i:6.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 20:19:28 | MOVE Bench -> Board: Lillia (i:8.0) <-> LeBlanc (i:4.0) | None | — | 177 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 4-7 | 20:19:38 | VENDEU: LeBlanc (i:4.0) | None | — | 190 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 27 | 27 | 135 | 27 | 23 | 46 | 0 | 0/63 |
| Jogador 2 | 34 | 34 | 170 | 34 | 31 | 62 | 0 | 0/70 |
| Jogador 3 | 29 | 29 | 145 | 29 | 24 | 48 | 0 | 0/60 |
| Jogador 4 | 23 | 23 | 115 | 23 | 19 | 40 | 0 | 0/44 |
| Jogador 5 | 30 | 30 | 150 | 30 | 29 | 52 | 0 | 0/51 |
| Jogador 6 | 41 | 41 | 205 | 41 | 33 | 80 | 0 | 0/54 |
| Jogador 7 | 41 | 41 | 205 | 41 | 30 | 75 | 0 | 0/77 |
| Jogador 8 | 26 | 26 | 130 | 26 | 22 | 44 | 0 | 0/39 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 73 | 73 | 73 | 0 | 71 | 0 | 73 | 73 | 73 | 21/22 |
| Jogador 2 | 96 | 96 | 96 | 0 | 88 | 0 | 96 | 96 | 96 | 17/18 |
| Jogador 3 | 76 | 76 | 76 | 0 | 73 | 0 | 76 | 76 | 76 | 20/21 |
| Jogador 4 | 63 | 63 | 63 | 0 | 63 | 0 | 63 | 63 | 63 | 18/19 |
| Jogador 5 | 82 | 82 | 82 | 0 | 74 | 0 | 82 | 82 | 82 | 15/16 |
| Jogador 6 | 122 | 122 | 122 | 0 | 109 | 0 | 122 | 122 | 122 | 14/15 |
| Jogador 7 | 122 | 122 | 122 | 0 | 112 | 0 | 122 | 122 | 122 | 21/12 |
| Jogador 8 | 70 | 70 | 70 | 0 | 69 | 0 | 70 | 70 | 70 | 14/15 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.0002854402409866452 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011309442110359669 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005030820611864328 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +6465b229-8025-4e7d-94de-1cd49fa76167 / -— |
| Jogador 1 | 1-4 | 9 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f712c9f5-96de-4ff5-93b8-5cad16b3cb05 / -— |
| Jogador 1 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3a74be8d-bf7c-4449-9f1b-d76521e73e6f / -— |
| Jogador 1 | 2-1 | 12 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +57652644-f861-47bc-addd-90760a272b22 / -— |
| Jogador 1 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0003535988216754049 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 14 | BUY | UNKNOWN | 95.0 | 4 | 8 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 15 | BUY | UNKNOWN | 95.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +56a8c7e1-c6a6-47e0-9a00-6416cf6f068f / -— |
| Jogador 1 | 2-2 | 16 | PASS | UNKNOWN | 95.0 | 4 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 17 | BUY | UNKNOWN | 90.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +ff10e482-7085-4e73-8a0c-fdd3f4938128 / -— |
| Jogador 1 | 2-3 | 18 | BUY | UNKNOWN | 90.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +6951a681-f5b9-4c22-9182-46b4d2c3cbb3 / -— |
| Jogador 1 | 2-3 | 19 | PASS | UNKNOWN | 90.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5299489498138428 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 20 | BUY | UNKNOWN | 84.0 | 4 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016408726572990417 | 0.0 | 0.0 | +d01cae02-d8ba-491e-841f-bf3120953933 / -— |
| Jogador 1 | 2-4 | 21 | PASS | UNKNOWN | 84.0 | 4 | 8 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 22 | BUY | UNKNOWN | 84.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +0c9ac713-08bd-4fa7-a94a-2ab70d7815ff / -— |
| Jogador 1 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 11 | 1 | 10.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 24 | PASS | UNKNOWN | 84.0 | 4 | 11 | 1 | 10.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 25 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 18 | 1 | 10.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005486160982400179 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0004275002866052091 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 27 | PASS | UNKNOWN | 79.0 | 5 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 28 | BUY | UNKNOWN | 73.0 | 5 | 26 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +07130d94-c79f-4052-b3e9-7f867421f01b / -— |
| Jogador 1 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 24 | 2 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00041317567229270935 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 30 | PASS | UNKNOWN | 73.0 | 5 | 24 | 2 | 14.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 31 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 33 | 3 | 14.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005909075262024999 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 33 | 3 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018398459069430828 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 33 | PASS | UNKNOWN | 73.0 | 5 | 33 | 3 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 34 | SELL | UNKNOWN | 63.0 | 5 | 44 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -f712c9f5-96de-4ff5-93b8-5cad16b3cb05 |
| Jogador 1 | 3-2 | 35 | BUY | UNKNOWN | 63.0 | 5 | 45 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +145f7470-8c0f-4957-b8d6-97939ddaeba1 / -— |
| Jogador 1 | 3-2 | 36 | PASS | UNKNOWN | 63.0 | 5 | 41 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5827829837799072 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 37 | SELL | UNKNOWN | 53.0 | 5 | 53 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb |
| Jogador 1 | 3-3 | 38 | PASS | UNKNOWN | 53.0 | 5 | 54 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 39 | SELL | UNKNOWN | 43.0 | 5 | 67 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -3a74be8d-bf7c-4449-9f1b-d76521e73e6f |
| Jogador 1 | 3-4 | 40 | SELL | UNKNOWN | 43.0 | 5 | 69 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -07130d94-c79f-4052-b3e9-7f867421f01b |
| Jogador 1 | 3-4 | 41 | PASS | UNKNOWN | 43.0 | 5 | 71 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 42 | SELL | UNKNOWN | 43.0 | 5 | 84 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -56a8c7e1-c6a6-47e0-9a00-6416cf6f068f |
| Jogador 1 | 3-5 | 43 | SELL | UNKNOWN | 43.0 | 5 | 86 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ff10e482-7085-4e73-8a0c-fdd3f4938128 |
| Jogador 1 | 3-5 | 44 | PASS | UNKNOWN | 43.0 | 5 | 88 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7162978649139404 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 45 | SELL | UNKNOWN | 43.0 | 5 | 99 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -6951a681-f5b9-4c22-9182-46b4d2c3cbb3 |
| Jogador 1 | 3-6 | 46 | CRAFT_AND_EQUIP | UNKNOWN | 43.0 | 5 | 101 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0026786555536091328 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 47 | PASS | UNKNOWN | 43.0 | 5 | 101 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5870494842529297 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 48 | SELL | UNKNOWN | 34.0 | 5 | 111 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3a43ff36-dccd-49a7-92d8-0b01e739ea89 |
| Jogador 1 | 3-7 | 49 | PASS | UNKNOWN | 34.0 | 5 | 114 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 50 | SELL | UNKNOWN | 34.0 | 5 | 124 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0c9ac713-08bd-4fa7-a94a-2ab70d7815ff |
| Jogador 1 | 4-1 | 51 | SELL | UNKNOWN | 34.0 | 5 | 127 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -145f7470-8c0f-4957-b8d6-97939ddaeba1 |
| Jogador 1 | 4-1 | 52 | PASS | UNKNOWN | 34.0 | 5 | 131 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 53 | BUY | UNKNOWN | 23.0 | 6 | 142 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5af104f2-7959-4ca5-91a9-7d44494532ea / -— |
| Jogador 1 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 23.0 | 6 | 139 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005406009731814265 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 55 | PASS | UNKNOWN | 23.0 | 6 | 139 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 56 | BUY | UNKNOWN | 12.0 | 6 | 150 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6388773b-0e99-40a9-8d68-895dcf16fce6 / -— |
| Jogador 1 | 4-3 | 57 | BUY | UNKNOWN | 12.0 | 6 | 147 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5920dc34-fc7a-4b87-88cd-2fa9ea29f4d1 / -— |
| Jogador 1 | 4-3 | 58 | PASS | UNKNOWN | 12.0 | 6 | 145 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0336546897888184 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 59 | BUY | UNKNOWN | 12.0 | 6 | 156 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a7893c5d-2faa-4292-9240-f3cc5813151e / -— |
| Jogador 1 | 4-4 | 60 | PASS | UNKNOWN | 12.0 | 6 | 154 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 61 | BUY | UNKNOWN | 12.0 | 6 | 164 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d175e09c-3ed6-4fb3-8c97-0c167862e29e / -— |
| Jogador 1 | 4-5 | 62 | CRAFT_AND_EQUIP | UNKNOWN | 12.0 | 6 | 160 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0015123862540349364 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 63 | PASS | UNKNOWN | 12.0 | 6 | 160 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 64 | BUY | UNKNOWN | 12.0 | 6 | 172 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4c1dab77-0e6d-401b-a341-40117b445957 / -— |
| Jogador 1 | 4-6 | 65 | PASS | UNKNOWN | 12.0 | 6 | 169 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.675100326538086 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 66 | BUY | UNKNOWN | 1.0 | 6 | 179 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6ea982ab-292d-42fc-99e6-d67c89f9f4fe / -— |
| Jogador 1 | 4-7 | 67 | SELL | UNKNOWN | 1.0 | 6 | 176 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5920dc34-fc7a-4b87-88cd-2fa9ea29f4d1 |
| Jogador 1 | 4-7 | 68 | PASS | UNKNOWN | 1.0 | 6 | 178 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 69 | SELL | UNKNOWN | 1.0 | 6 | 188 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a7893c5d-2faa-4292-9240-f3cc5813151e |
| Jogador 1 | 5-1 | 70 | PASS | UNKNOWN | 1.0 | 6 | 190 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 71 | SELL | UNKNOWN | 1.0 | 6 | 200 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6388773b-0e99-40a9-8d68-895dcf16fce6 |
| Jogador 1 | 5-2 | 72 | MOVE_BENCH | UNKNOWN | 1.0 | 6 | 203 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.016049494966864586 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 73 | PASS | UNKNOWN | 1.0 | 6 | 203 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | -0.4285714328289032 | +— / -24247863-54d4-4674-86e9-9a45609a440e,4c1dab77-0e6d-401b-a341-40117b445957,57652644-f861-47bc-addd-90760a272b22,5af104f2-7959-4ca5-91a9-7d44494532ea,6465b229-8025-4e7d-94de-1cd49fa76167,6ea982ab-292d-42fc-99e6-d67c89f9f4fe,ba82e61e-9068-4e02-b710-5419c194d2ff,d01cae02-d8ba-491e-841f-bf3120953933,d175e09c-3ed6-4fb3-8c97-0c167862e29e |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.010486784391105175 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.014672055840492249 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003008113941177726 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 / -— |
| Jogador 2 | 1-4 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015263285487890244 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3eefd13b-5716-4917-a616-c3589f115098 / -— |
| Jogador 2 | 2-1 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.018198473379015923 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002955201780423522 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 14 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-2 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.014410213567316532 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 16 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 17 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8c364966-f97c-4f54-b087-ddd182a9f8ea / -— |
| Jogador 2 | 2-3 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006445300532504916 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 19 | PASS | UNKNOWN | 100.0 | 4 | 11 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.687049627304077 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 20 | BUY | UNKNOWN | 100.0 | 4 | 19 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d1840f93-35b0-4e88-b58e-eea7267beedc / -— |
| Jogador 2 | 2-4 | 21 | PASS | UNKNOWN | 100.0 | 4 | 17 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 22 | BUY | UNKNOWN | 100.0 | 4 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6a071ec5-c3f4-41b3-a0d8-c1aee62cffee / -— |
| Jogador 2 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002058715093880892 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 24 | PASS | UNKNOWN | 100.0 | 4 | 21 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.637049674987793 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 25 | BUY | UNKNOWN | 100.0 | 5 | 30 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +97fc5647-5995-4f21-aa03-13454546919a / -— |
| Jogador 2 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 27 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018501738086342812 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 27 | PASS | UNKNOWN | 100.0 | 5 | 27 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5370495319366455 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 28 | BUY | UNKNOWN | 100.0 | 5 | 37 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +729ccd5b-adc5-4bca-9523-dcb532e93ecb / -— |
| Jogador 2 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 34 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019920305348932743 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 30 | PASS | UNKNOWN | 100.0 | 5 | 34 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 31 | BUY | UNKNOWN | 100.0 | 5 | 44 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4312fba1-1471-4fb3-af6f-257248fa1437 / -— |
| Jogador 2 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 42 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004376346245408058 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 33 | PASS | UNKNOWN | 100.0 | 5 | 42 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5870494842529297 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 34 | BUY | UNKNOWN | 91.0 | 5 | 51 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +584e7960-a541-4d45-8ea1-8a75e288c387 / -— |
| Jogador 2 | 3-2 | 35 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 50 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014562206342816353 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 36 | PASS | UNKNOWN | 91.0 | 5 | 50 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 37 | SELL | UNKNOWN | 91.0 | 5 | 61 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -584e7960-a541-4d45-8ea1-8a75e288c387 |
| Jogador 2 | 3-3 | 38 | PASS | UNKNOWN | 91.0 | 5 | 62 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 39 | SELL | UNKNOWN | 91.0 | 5 | 74 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e0168c63-e704-4dde-8311-b514c6f4093b |
| Jogador 2 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 75 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019916915334761143 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 41 | PASS | UNKNOWN | 91.0 | 5 | 75 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 42 | SELL | UNKNOWN | 91.0 | 5 | 86 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d1840f93-35b0-4e88-b58e-eea7267beedc |
| Jogador 2 | 3-5 | 43 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 88 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01455407403409481 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 44 | PASS | UNKNOWN | 91.0 | 5 | 88 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 45 | SELL | UNKNOWN | 91.0 | 5 | 100 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -729ccd5b-adc5-4bca-9523-dcb532e93ecb |
| Jogador 2 | 3-6 | 46 | SELL | UNKNOWN | 91.0 | 5 | 103 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8c364966-f97c-4f54-b087-ddd182a9f8ea |
| Jogador 2 | 3-6 | 47 | PASS | UNKNOWN | 91.0 | 5 | 106 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 48 | SELL | UNKNOWN | 91.0 | 5 | 118 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3eefd13b-5716-4917-a616-c3589f115098 |
| Jogador 2 | 3-7 | 49 | PASS | UNKNOWN | 91.0 | 5 | 121 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 50 | SELL | UNKNOWN | 91.0 | 5 | 132 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6a071ec5-c3f4-41b3-a0d8-c1aee62cffee |
| Jogador 2 | 4-1 | 51 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 135 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002307301328983158 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 52 | PASS | UNKNOWN | 91.0 | 5 | 135 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.850498914718628 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 53 | BUY | UNKNOWN | 91.0 | 6 | 148 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3fdd5708-2e07-4636-a598-d872f57e1c16 / -— |
| Jogador 2 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 91.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001354416599497199 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 55 | PASS | UNKNOWN | 91.0 | 6 | 145 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.675100326538086 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 56 | BUY | UNKNOWN | 80.0 | 6 | 155 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +104aaac3-252c-4c1b-9ad8-fc10a35c6cda / -— |
| Jogador 2 | 4-3 | 57 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 152 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -4.3073569599982875e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 58 | PASS | UNKNOWN | 80.0 | 6 | 152 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.675100326538086 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 59 | BUY | UNKNOWN | 69.0 | 6 | 163 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +e1867f53-f97a-4c7a-bce3-24aa037ce27f / -— |
| Jogador 2 | 4-4 | 60 | PASS | UNKNOWN | 69.0 | 6 | 161 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 61 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 172 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006204576697200537 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 62 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 172 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 1.1708150395861594e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 63 | PASS | UNKNOWN | 69.0 | 6 | 172 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 64 | MOVE_BENCH | UNKNOWN | 58.0 | 6 | 183 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00020340575429145247 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 65 | PASS | UNKNOWN | 58.0 | 6 | 183 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.850498914718628 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 66 | MOVE_BENCH | UNKNOWN | 58.0 | 6 | 194 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006204576697200537 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 67 | MOVE_BENCH | UNKNOWN | 58.0 | 6 | 194 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 1.1708150395861594e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 68 | PASS | UNKNOWN | 58.0 | 6 | 194 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 69 | SELL | UNKNOWN | 58.0 | 6 | 204 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -4312fba1-1471-4fb3-af6f-257248fa1437 |
| Jogador 2 | 5-1 | 70 | PASS | UNKNOWN | 58.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.935351610183716 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 71 | SELL | UNKNOWN | 58.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -97fc5647-5995-4f21-aa03-13454546919a |
| Jogador 2 | 5-2 | 72 | MOVE_BENCH | UNKNOWN | 58.0 | 6 | 221 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00021138243027962744 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 73 | PASS | UNKNOWN | 58.0 | 6 | 221 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 74 | SELL | UNKNOWN | 58.0 | 6 | 233 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e1867f53-f97a-4c7a-bce3-24aa037ce27f |
| Jogador 2 | 5-3 | 75 | CRAFT_AND_EQUIP | UNKNOWN | 58.0 | 6 | 235 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.007319685071706772 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 76 | PASS | UNKNOWN | 58.0 | 6 | 235 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 77 | BUY | UNKNOWN | 58.0 | 6 | 247 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +64215569-2a69-410d-a2f9-172544bef858 / -— |
| Jogador 2 | 5-4 | 78 | MOVE_BENCH | UNKNOWN | 58.0 | 6 | 243 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.016253715381026268 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 79 | PASS | UNKNOWN | 58.0 | 6 | 243 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 80 | SELL | UNKNOWN | 58.0 | 6 | 254 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -104aaac3-252c-4c1b-9ad8-fc10a35c6cda |
| Jogador 2 | 5-5 | 81 | EQUIP_FROM_INVENTORY | UNKNOWN | 58.0 | 6 | 257 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0013117119669914246 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 82 | PASS | UNKNOWN | 58.0 | 6 | 257 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.832144260406494 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 83 | BUY | UNKNOWN | 44.0 | 6 | 267 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0b38218d-9c50-41ac-b761-115c054bf314 / -— |
| Jogador 2 | 5-6 | 84 | MOVE_BENCH | UNKNOWN | 44.0 | 6 | 264 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010253715328872204 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 85 | MOVE_BENCH | UNKNOWN | 44.0 | 6 | 264 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004748447798192501 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 86 | PASS | UNKNOWN | 44.0 | 6 | 264 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7996766567230225 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 87 | SELL | UNKNOWN | 31.0 | 6 | 275 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3fdd5708-2e07-4636-a598-d872f57e1c16 |
| Jogador 2 | 5-7 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 6 | 278 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.012893333099782467 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 89 | PASS | UNKNOWN | 31.0 | 6 | 278 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 90 | EQUIP_FROM_INVENTORY | UNKNOWN | 31.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0007645112928003073 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 91 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0024887281470000744 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 92 | PASS | UNKNOWN | 31.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8499999046325684 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 93 | CRAFT_AND_EQUIP | UNKNOWN | 16.0 | 6 | 300 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0016543474048376083 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 94 | CRAFT_AND_EQUIP | UNKNOWN | 16.0 | 6 | 300 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0021223954390734434 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 95 | CRAFT_AND_EQUIP | UNKNOWN | 16.0 | 6 | 300 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0019985574763268232 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 96 | PASS | UNKNOWN | 16.0 | 6 | 300 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | 0.4285714328289032 | +— / -0b38218d-9c50-41ac-b761-115c054bf314,561fb9a8-e987-4935-b11c-6c6104ced65d,64215569-2a69-410d-a2f9-172544bef858,9a6f90da-bbac-4ba0-b2a3-729a1a2deab5,de00430a-8a57-423c-887c-317d53c2cdd3,fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.014971657656133175 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00028919128817506135 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01496718730777502 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c70251e8-af44-4466-808f-d49e9e5f57e9 / -— |
| Jogador 3 | 2-1 | 12 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +70d8224e-5996-4629-b4f6-761ef5f01525 / -— |
| Jogador 3 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002227556658908725 | -2.579948902130127 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 14 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 15 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 4 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010768619365990162 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 16 | PASS | UNKNOWN | 94.0 | 4 | 4 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 17 | BUY | UNKNOWN | 94.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +29f10cb7-6575-47ca-b583-057992a08253 / -— |
| Jogador 3 | 2-3 | 18 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +475e5206-4f54-4bbb-9db9-99d1895f0887 / -— |
| Jogador 3 | 2-3 | 19 | PASS | UNKNOWN | 94.0 | 4 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 20 | BUY | UNKNOWN | 94.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +4c8a9a18-68d8-4672-a96d-bb09816257dc / -— |
| Jogador 3 | 2-4 | 21 | PASS | UNKNOWN | 94.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 22 | BUY | UNKNOWN | 94.0 | 4 | 15 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +cdb48eea-209d-4833-9a68-79df61990332 / -— |
| Jogador 3 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0001736423437250778 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 24 | PASS | UNKNOWN | 94.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.637049674987793 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 25 | BUY | UNKNOWN | 94.0 | 5 | 20 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +d97b6383-1870-48d1-a9b8-6a8ce153c9ce / -— |
| Jogador 3 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0006948718801140785 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 27 | PASS | UNKNOWN | 94.0 | 5 | 18 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.379948854446411 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 28 | BUY | UNKNOWN | 88.0 | 5 | 24 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008212237618863583 | 0.0 | 0.0 | +79786887-d318-4836-b2f0-c0f03e86cbe5 / -— |
| Jogador 3 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 21 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00021778987138532102 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 30 | PASS | UNKNOWN | 88.0 | 5 | 21 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 31 | BUY | UNKNOWN | 88.0 | 5 | 28 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c3f8419e-a450-4247-bb65-8de8dba1c8ee / -— |
| Jogador 3 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 25 | 2 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026843068189918995 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 33 | PASS | UNKNOWN | 88.0 | 5 | 25 | 2 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 34 | PASS | UNKNOWN | 88.0 | 5 | 33 | 3 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 35 | PASS | UNKNOWN | 88.0 | 5 | 33 | 3 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 36 | PASS | UNKNOWN | 88.0 | 5 | 33 | 3 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.76159405708313 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 37 | PASS | UNKNOWN | 88.0 | 5 | 43 | 4 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 38 | PASS | UNKNOWN | 88.0 | 5 | 43 | 4 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 39 | SELL | UNKNOWN | 88.0 | 5 | 54 | 5 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -54a7d128-a897-4695-8240-9583c367fe28 |
| Jogador 3 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 55 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0051474254578351974 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 41 | PASS | UNKNOWN | 88.0 | 5 | 55 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 42 | SELL | UNKNOWN | 88.0 | 5 | 66 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ab6084b0-65df-4a70-8591-687b320d98b6 |
| Jogador 3 | 3-5 | 43 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 68 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017913606716319919 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 44 | PASS | UNKNOWN | 88.0 | 5 | 68 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 45 | SELL | UNKNOWN | 88.0 | 5 | 80 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -70d8224e-5996-4629-b4f6-761ef5f01525 |
| Jogador 3 | 3-6 | 46 | SELL | UNKNOWN | 88.0 | 5 | 82 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -475e5206-4f54-4bbb-9db9-99d1895f0887 |
| Jogador 3 | 3-6 | 47 | PASS | UNKNOWN | 88.0 | 5 | 84 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 48 | SELL | UNKNOWN | 78.0 | 5 | 94 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c3f8419e-a450-4247-bb65-8de8dba1c8ee |
| Jogador 3 | 3-7 | 49 | PASS | UNKNOWN | 78.0 | 5 | 97 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 50 | SELL | UNKNOWN | 78.0 | 5 | 107 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4c8a9a18-68d8-4672-a96d-bb09816257dc |
| Jogador 3 | 4-1 | 51 | SELL | UNKNOWN | 78.0 | 5 | 110 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -cdb48eea-209d-4833-9a68-79df61990332 |
| Jogador 3 | 4-1 | 52 | PASS | UNKNOWN | 78.0 | 5 | 113 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.675100326538086 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 53 | BUY | UNKNOWN | 67.0 | 6 | 124 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0534477f-2ff8-47a7-b71b-1a1d5430589e / -— |
| Jogador 3 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 67.0 | 6 | 121 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002022404223680496 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 55 | PASS | UNKNOWN | 67.0 | 6 | 121 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.933654546737671 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 56 | BUY | UNKNOWN | 67.0 | 6 | 132 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +395ae945-c8a2-4d80-98a4-5eb6887b8f78 / -— |
| Jogador 3 | 4-3 | 57 | CRAFT_AND_EQUIP | UNKNOWN | 67.0 | 6 | 128 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.003530555870383978 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 58 | PASS | UNKNOWN | 67.0 | 6 | 128 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 59 | BUY | UNKNOWN | 55.0 | 6 | 138 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f4173576-aa2e-4a93-94ec-ecd49d90d2b7 / -— |
| Jogador 3 | 4-4 | 60 | PASS | UNKNOWN | 55.0 | 6 | 135 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 61 | BUY | UNKNOWN | 55.0 | 6 | 145 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a58767a1-d7c1-48e9-94ae-df46a364ef92 / -— |
| Jogador 3 | 4-5 | 62 | CRAFT_AND_EQUIP | UNKNOWN | 55.0 | 6 | 142 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.003299844218418002 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 63 | PASS | UNKNOWN | 55.0 | 6 | 142 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.983654499053955 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 64 | BUY | UNKNOWN | 55.0 | 6 | 153 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +cba152f4-af54-4d82-a35d-67aa165174be / -— |
| Jogador 3 | 4-6 | 65 | PASS | UNKNOWN | 55.0 | 6 | 150 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 66 | BUY | UNKNOWN | 44.0 | 6 | 160 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +68301141-c9f1-4303-9775-753520772836 / -— |
| Jogador 3 | 4-7 | 67 | SELL | UNKNOWN | 44.0 | 6 | 158 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -68301141-c9f1-4303-9775-753520772836 |
| Jogador 3 | 4-7 | 68 | PASS | UNKNOWN | 44.0 | 6 | 160 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 69 | BUY | UNKNOWN | 44.0 | 6 | 170 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008190362714231014 | 0.0 | 0.0 | +a64cf09b-42bf-494e-9603-d387b6740200 / -— |
| Jogador 3 | 5-1 | 70 | PASS | UNKNOWN | 44.0 | 6 | 168 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 71 | SELL | UNKNOWN | 29.0 | 6 | 179 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.003000000026077032 | 0.0 | 0.0 | +— / -a64cf09b-42bf-494e-9603-d387b6740200 |
| Jogador 3 | 5-2 | 72 | SELL | UNKNOWN | 29.0 | 6 | 181 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0534477f-2ff8-47a7-b71b-1a1d5430589e |
| Jogador 3 | 5-2 | 73 | PASS | UNKNOWN | 29.0 | 6 | 184 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.799999952316284 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 74 | SELL | UNKNOWN | 14.0 | 6 | 195 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -f4173576-aa2e-4a93-94ec-ecd49d90d2b7 |
| Jogador 3 | 5-3 | 75 | CRAFT_AND_EQUIP | UNKNOWN | 14.0 | 6 | 198 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.00034652184695005417 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 76 | PASS | UNKNOWN | 14.0 | 6 | 198 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.799999952316284 | -0.1428571492433548 | +— / -29f10cb7-6575-47ca-b583-057992a08253,36f58657-5835-4389-95e9-a7d26464c2aa,395ae945-c8a2-4d80-98a4-5eb6887b8f78,405de1b8-45c1-4b7f-b044-f12b819507c3,79786887-d318-4836-b2f0-c0f03e86cbe5,8a68772c-3f02-4f2e-882b-4fa69fbb6750,a58767a1-d7c1-48e9-94ae-df46a364ef92,c70251e8-af44-4466-808f-d49e9e5f57e9,cba152f4-af54-4d82-a35d-67aa165174be,d97b6383-1870-48d1-a9b8-6a8ce153c9ce |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.014971657656133175 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0039032429922372103 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 1-4 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +eddd35aa-7d38-4d71-8984-e4768f06379e / -— |
| Jogador 4 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +838eb81f-88a4-41a2-b2e5-7d6784d86773 / -— |
| Jogador 4 | 2-1 | 12 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005229119211435318 | 0.0 | 0.0 | +c05579e6-aa73-434f-8a91-c58d68a81ced / -— |
| Jogador 4 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004156040493398905 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 14 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 15 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +e989a0cc-848a-4c45-b153-315877aee8f7 / -— |
| Jogador 4 | 2-2 | 16 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 17 | BUY | UNKNOWN | 95.0 | 4 | 8 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9db562a0-c8a9-4291-8623-b7b6afbf2606 / -— |
| Jogador 4 | 2-3 | 18 | BUY | UNKNOWN | 95.0 | 4 | 6 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +89740fc1-ac0c-4a0b-9e85-1832d5c3acc4 / -— |
| Jogador 4 | 2-3 | 19 | PASS | UNKNOWN | 95.0 | 4 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 20 | BUY | UNKNOWN | 90.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016408726572990417 | 0.0 | 0.0 | +0b62545c-1de0-47d8-bb4c-119f7e1526b3 / -— |
| Jogador 4 | 2-4 | 21 | PASS | UNKNOWN | 90.0 | 4 | 8 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 22 | BUY | UNKNOWN | 90.0 | 4 | 14 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a92eca5d-299f-4f4d-a16b-d23981ef719f / -— |
| Jogador 4 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 11 | 1 | 12.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013917534612119198 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 24 | PASS | UNKNOWN | 90.0 | 4 | 11 | 1 | 14.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3215126991271973 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 25 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 18 | 1 | 14.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00035529729211702943 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 26 | BUY | UNKNOWN | 85.0 | 5 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a / -— |
| Jogador 4 | 2-6 | 27 | PASS | UNKNOWN | 85.0 | 5 | 15 | 1 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 28 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 22 | 2 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0018452604999765754 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 22 | 2 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011688956059515476 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 30 | PASS | UNKNOWN | 85.0 | 5 | 22 | 2 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 31 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 29 | 2 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000704055477399379 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 29 | 2 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011487320065498352 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 33 | PASS | UNKNOWN | 85.0 | 5 | 29 | 2 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 34 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 36 | 3 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025346975307911634 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 35 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 36 | 3 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0003556004085112363 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 36 | PASS | UNKNOWN | 75.0 | 5 | 36 | 3 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7162978649139404 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 37 | SELL | UNKNOWN | 75.0 | 5 | 45 | 4 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -eddd35aa-7d38-4d71-8984-e4768f06379e |
| Jogador 4 | 3-3 | 38 | PASS | UNKNOWN | 75.0 | 5 | 46 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 39 | BUY | UNKNOWN | 65.0 | 5 | 55 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7fd03119-ac82-49e1-b3bb-3a0caa31011f / -— |
| Jogador 4 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 65.0 | 5 | 53 | 5 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025563762756064534 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 41 | PASS | UNKNOWN | 65.0 | 5 | 53 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 42 | SELL | UNKNOWN | 65.0 | 5 | 63 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -838eb81f-88a4-41a2-b2e5-7d6784d86773 |
| Jogador 4 | 3-5 | 43 | SELL | UNKNOWN | 65.0 | 5 | 64 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -89740fc1-ac0c-4a0b-9e85-1832d5c3acc4 |
| Jogador 4 | 3-5 | 44 | PASS | UNKNOWN | 65.0 | 5 | 65 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5370495319366455 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 45 | SELL | UNKNOWN | 56.0 | 5 | 76 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7fd03119-ac82-49e1-b3bb-3a0caa31011f |
| Jogador 4 | 3-6 | 46 | SELL | UNKNOWN | 56.0 | 5 | 78 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e989a0cc-848a-4c45-b153-315877aee8f7 |
| Jogador 4 | 3-6 | 47 | PASS | UNKNOWN | 56.0 | 5 | 80 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 48 | SELL | UNKNOWN | 45.0 | 5 | 91 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9db562a0-c8a9-4291-8623-b7b6afbf2606 |
| Jogador 4 | 3-7 | 49 | PASS | UNKNOWN | 45.0 | 5 | 93 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 50 | SELL | UNKNOWN | 45.0 | 5 | 104 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4e00fb2f-75c1-4580-bd09-cb73c31af01f |
| Jogador 4 | 4-1 | 51 | MOVE_BENCH | UNKNOWN | 45.0 | 5 | 107 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002002263441681862 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 52 | PASS | UNKNOWN | 45.0 | 5 | 107 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8251004219055176 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 53 | BUY | UNKNOWN | 34.0 | 6 | 118 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4363594b-375b-45d4-9b1a-0c1ab96367a1 / -— |
| Jogador 4 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 34.0 | 6 | 116 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0035748775117099285 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 55 | PASS | UNKNOWN | 34.0 | 6 | 116 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7640366554260254 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 56 | BUY | UNKNOWN | 22.0 | 6 | 128 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7bcf9a7f-a7c9-44a7-9d12-e1ba998b23ed / -— |
| Jogador 4 | 4-3 | 57 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 125 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011462429538369179 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 58 | PASS | UNKNOWN | 22.0 | 6 | 125 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.864036798477173 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 59 | BUY | UNKNOWN | 10.0 | 6 | 138 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +ea88d306-ae6b-4dbe-b559-3371ba39613a / -— |
| Jogador 4 | 4-4 | 60 | PASS | UNKNOWN | 10.0 | 6 | 136 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 61 | BUY | UNKNOWN | 10.0 | 6 | 149 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +c49cf468-6fa4-4d94-bc3a-9dc8f7111626 / -— |
| Jogador 4 | 4-5 | 62 | MOVE_BENCH | UNKNOWN | 10.0 | 6 | 146 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002037845115410164 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 63 | PASS | UNKNOWN | 10.0 | 6 | 146 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8140368461608887 | -1.0 | +— / -0b62545c-1de0-47d8-bb4c-119f7e1526b3,4363594b-375b-45d4-9b1a-0c1ab96367a1,7bcf9a7f-a7c9-44a7-9d12-e1ba998b23ed,95829f2e-ad17-448d-a385-fdcf81872dc8,9614eae9-6f31-48db-a3be-9b4b2c5034c8,a19fc47b-fc81-49b2-bc25-d25d58b8deef,a92eca5d-299f-4f4d-a16b-d23981ef719f,b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a,c05579e6-aa73-434f-8a91-c58d68a81ced,c49cf468-6fa4-4d94-bc3a-9dc8f7111626,df71e10d-846b-4b12-8eb4-53633834303f,ea88d306-ae6b-4dbe-b559-3371ba39613a |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.005100714508444071 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019486287608742714 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4a7ac9c5-c110-4566-80e5-25d9e6033799 / -— |
| Jogador 5 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0005749121773988008 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 10.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017248740419745445 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df330dae-9fc1-440f-896d-a733d052e5ba / -— |
| Jogador 5 | 2-1 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00020339673210401088 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012173822615295649 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 14 | BUY | UNKNOWN | 95.0 | 4 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0debca82-3a2a-44ba-af48-83211d5e5243 / -— |
| Jogador 5 | 2-2 | 15 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 4 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0003639840870164335 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 16 | PASS | UNKNOWN | 95.0 | 4 | 4 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 17 | BUY | UNKNOWN | 95.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +0da2c93c-0c62-4fe0-94ff-688f086141e3 / -— |
| Jogador 5 | 2-3 | 18 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0034180330112576485 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 19 | PASS | UNKNOWN | 95.0 | 4 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 20 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014060494489967823 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 21 | PASS | UNKNOWN | 89.0 | 4 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 22 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 20 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00033887181780301034 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 20 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001452309195883572 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 24 | PASS | UNKNOWN | 89.0 | 4 | 20 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4799489974975586 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 25 | BUY | UNKNOWN | 83.0 | 5 | 28 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +ae570779-3ae8-49b3-acdb-607fc512fcea / -— |
| Jogador 5 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 26 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001688448479399085 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 27 | PASS | UNKNOWN | 83.0 | 5 | 26 | 2 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 28 | BUY | UNKNOWN | 83.0 | 5 | 34 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c5593e47-f48a-4362-b230-dfa3d7d36ec9 / -— |
| Jogador 5 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 33 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009868573397397995 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 30 | PASS | UNKNOWN | 83.0 | 5 | 33 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 31 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 41 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001355209737084806 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 41 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01298941858112812 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 33 | PASS | UNKNOWN | 83.0 | 5 | 41 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 34 | BUY | UNKNOWN | 83.0 | 5 | 52 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013659619726240635 | 0.0 | 0.0 | +d218597b-b641-4a4c-867a-41227b83fcff / -ae570779-3ae8-49b3-acdb-607fc512fcea,df7d3860-9b2e-45ed-b564-281d95e64e82 |
| Jogador 5 | 3-2 | 35 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 50 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00015405419981107116 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 36 | PASS | UNKNOWN | 83.0 | 5 | 50 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5370495319366455 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 37 | SELL | UNKNOWN | 74.0 | 5 | 60 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0da2c93c-0c62-4fe0-94ff-688f086141e3 |
| Jogador 5 | 3-3 | 38 | PASS | UNKNOWN | 74.0 | 5 | 61 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 39 | SELL | UNKNOWN | 63.0 | 5 | 72 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.003000000026077032 | 0.0 | 0.0 | +— / -d218597b-b641-4a4c-867a-41227b83fcff |
| Jogador 5 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 77 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00017543297144584358 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 41 | PASS | UNKNOWN | 63.0 | 5 | 77 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 42 | SELL | UNKNOWN | 63.0 | 5 | 88 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -df330dae-9fc1-440f-896d-a733d052e5ba |
| Jogador 5 | 3-5 | 43 | CRAFT_AND_EQUIP | UNKNOWN | 63.0 | 5 | 91 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.005393792875111103 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 44 | PASS | UNKNOWN | 63.0 | 5 | 91 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7327828407287598 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 45 | BUY | UNKNOWN | 53.0 | 5 | 102 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005130834877490997 | 0.0 | 0.0 | +1457cd1e-c240-4ce5-9217-a91bddfc8807 / -— |
| Jogador 5 | 3-6 | 46 | MOVE_BENCH | UNKNOWN | 53.0 | 5 | 100 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01144238281995058 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 47 | PASS | UNKNOWN | 53.0 | 5 | 100 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7662978172302246 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 48 | SELL | UNKNOWN | 53.0 | 5 | 111 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c5593e47-f48a-4362-b230-dfa3d7d36ec9 |
| Jogador 5 | 3-7 | 49 | PASS | UNKNOWN | 53.0 | 5 | 112 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 50 | EQUIP_FROM_INVENTORY | UNKNOWN | 53.0 | 5 | 122 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 1.980132219614461e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 51 | CRAFT_AND_EQUIP | UNKNOWN | 53.0 | 5 | 122 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0012056151172146201 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 52 | PASS | UNKNOWN | 53.0 | 5 | 122 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 53 | BUY | UNKNOWN | 53.0 | 6 | 134 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d9fdb961-a3e3-4e39-9970-e46ffd59fc3b / -— |
| Jogador 5 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 130 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 4.956461998517625e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 55 | PASS | UNKNOWN | 53.0 | 6 | 130 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.850498914718628 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 56 | BUY | UNKNOWN | 53.0 | 6 | 142 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +72c247af-bdc3-410c-98dd-dd72b56f2818 / -— |
| Jogador 5 | 4-3 | 57 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 139 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0143619729205966 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 58 | PASS | UNKNOWN | 53.0 | 6 | 139 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 59 | BUY | UNKNOWN | 53.0 | 6 | 151 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ad19ac66-9f86-4c29-8ae7-7222164aece1 / -— |
| Jogador 5 | 4-4 | 60 | PASS | UNKNOWN | 53.0 | 6 | 149 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 61 | BUY | UNKNOWN | 53.0 | 6 | 160 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.016373634338378906 | 0.0 | 0.0 | +8d6123c4-0ba0-4ff7-b01b-57c4f9e8780e / -1457cd1e-c240-4ce5-9217-a91bddfc8807,4a7ac9c5-c110-4566-80e5-25d9e6033799 |
| Jogador 5 | 4-5 | 62 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 158 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0024980553425848484 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 63 | PASS | UNKNOWN | 53.0 | 6 | 158 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 64 | MOVE_BENCH | UNKNOWN | 42.0 | 6 | 168 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01601400226354599 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 65 | PASS | UNKNOWN | 42.0 | 6 | 168 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 66 | MOVE_BENCH | UNKNOWN | 42.0 | 6 | 179 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008229091763496399 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 67 | MOVE_BENCH | UNKNOWN | 42.0 | 6 | 179 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0006602280773222446 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 68 | PASS | UNKNOWN | 42.0 | 6 | 179 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 69 | SELL | UNKNOWN | 42.0 | 6 | 189 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0044999998062849045 | 0.0 | 0.0 | +— / -8d6123c4-0ba0-4ff7-b01b-57c4f9e8780e |
| Jogador 5 | 5-1 | 70 | PASS | UNKNOWN | 42.0 | 6 | 194 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | -2.78214430809021 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 71 | EQUIP_FROM_INVENTORY | UNKNOWN | 28.0 | 6 | 204 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.005179500672966242 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 28.0 | 6 | 204 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0018352273618802428 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 73 | PASS | UNKNOWN | 28.0 | 6 | 204 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.832144260406494 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 74 | BUY | UNKNOWN | 14.0 | 6 | 215 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b6883c6a-7149-4088-8506-20bd8dfed6a5 / -— |
| Jogador 5 | 5-3 | 75 | MOVE_BENCH | UNKNOWN | 14.0 | 6 | 213 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.017133349552750587 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 76 | PASS | UNKNOWN | 14.0 | 6 | 213 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 77 | SELL | UNKNOWN | 14.0 | 6 | 224 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d9fdb961-a3e3-4e39-9970-e46ffd59fc3b |
| Jogador 5 | 5-4 | 78 | EQUIP_FROM_INVENTORY | UNKNOWN | 14.0 | 6 | 228 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.012848762795329094 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 79 | PASS | UNKNOWN | 14.0 | 6 | 228 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 80 | EQUIP_FROM_INVENTORY | UNKNOWN | 14.0 | 6 | 239 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0024017177056521177 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 14.0 | 6 | 239 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0015294067561626434 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 82 | PASS | UNKNOWN | 14.0 | 6 | 239 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8821442127227783 | 0.1428571492433548 | +— / -0debca82-3a2a-44ba-af48-83211d5e5243,4c71fb0c-00db-4e1e-8563-2ca901248b7f,72c247af-bdc3-410c-98dd-dd72b56f2818,ad19ac66-9f86-4c29-8ae7-7222164aece1,b6883c6a-7149-4088-8506-20bd8dfed6a5,f9c418e0-f8aa-4492-8b97-8855ce3af370 |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.005130387376993895 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.003301044926047325 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f29b0444-8dd6-44a6-9a04-824febf737a0 / -— |
| Jogador 6 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002930943388491869 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 10.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c19cf6a8-c66e-4670-b0fc-fb83453f22e7 / -— |
| Jogador 6 | 1-4 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019072314724326134 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +75005e9c-56d1-48d6-815e-573e489e3dd7 / -— |
| Jogador 6 | 2-1 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006832475773990154 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007438803091645241 | 2.7370495796203613 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 14 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +43da0d73-facd-488b-b856-94e9496a97f9 / -— |
| Jogador 6 | 2-2 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000860844214912504 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 16 | PASS | UNKNOWN | 100.0 | 4 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012184377759695053 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 12 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015811922028660774 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 19 | PASS | UNKNOWN | 100.0 | 4 | 12 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.637049674987793 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 20 | BUY | UNKNOWN | 100.0 | 4 | 20 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +a1c62c5f-385c-49ba-ac65-9dff28493faf / -— |
| Jogador 6 | 2-4 | 21 | PASS | UNKNOWN | 100.0 | 4 | 17 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 22 | BUY | UNKNOWN | 100.0 | 4 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c7d30607-e33e-4e6e-902a-3fd37223a8de / -— |
| Jogador 6 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 22 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 24 | PASS | UNKNOWN | 100.0 | 4 | 22 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 25 | BUY | UNKNOWN | 100.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0045451014302670956 | 0.0 | 0.0 | +2938180d-94e5-4bb7-832e-baa51f820ba2 / -— |
| Jogador 6 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 28 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00015495442494284362 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 27 | PASS | UNKNOWN | 100.0 | 5 | 28 | 2 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.804367780685425 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 28 | BUY | UNKNOWN | 100.0 | 5 | 38 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +9a2e6aa1-9428-40ac-8f98-e3d4995e6a7d / -— |
| Jogador 6 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 35 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 30 | PASS | UNKNOWN | 100.0 | 5 | 35 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 45 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005164018832147121 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 45 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010530976578593254 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 33 | PASS | UNKNOWN | 100.0 | 5 | 45 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7662978172302246 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 34 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 58 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 35 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 58 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008530976250767708 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 36 | PASS | UNKNOWN | 100.0 | 5 | 58 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 72 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00899212434887886 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 38 | PASS | UNKNOWN | 100.0 | 5 | 72 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 39 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 86 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 86 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004992123693227768 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 41 | PASS | UNKNOWN | 100.0 | 5 | 86 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 42 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 99 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0125309769064188 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 43 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 99 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 44 | PASS | UNKNOWN | 100.0 | 5 | 99 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9115941524505615 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 45 | SELL | UNKNOWN | 100.0 | 5 | 113 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c19cf6a8-c66e-4670-b0fc-fb83453f22e7 |
| Jogador 6 | 3-6 | 46 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 115 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010530976578593254 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 47 | PASS | UNKNOWN | 100.0 | 5 | 115 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 48 | SELL | UNKNOWN | 100.0 | 5 | 129 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9a2e6aa1-9428-40ac-8f98-e3d4995e6a7d |
| Jogador 6 | 3-7 | 49 | PASS | UNKNOWN | 100.0 | 5 | 132 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 50 | SELL | UNKNOWN | 100.0 | 5 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a1c62c5f-385c-49ba-ac65-9dff28493faf |
| Jogador 6 | 4-1 | 51 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 148 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.009276527911424637 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 52 | PASS | UNKNOWN | 100.0 | 5 | 148 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 53 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 162 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 162 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0061882915906608105 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 55 | PASS | UNKNOWN | 100.0 | 6 | 162 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 56 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 172 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01754165254533291 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 57 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 172 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 58 | PASS | UNKNOWN | 89.0 | 6 | 172 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.850498914718628 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 59 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 183 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015541652217507362 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 60 | PASS | UNKNOWN | 89.0 | 6 | 183 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 61 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 193 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00791075173765421 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 62 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 193 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 63 | PASS | UNKNOWN | 89.0 | 6 | 193 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.933654546737671 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 64 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 205 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00756307877600193 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 65 | PASS | UNKNOWN | 89.0 | 6 | 205 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 66 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 217 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015639321878552437 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 67 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 217 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006742280907928944 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 68 | PASS | UNKNOWN | 89.0 | 6 | 217 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 69 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 228 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 70 | PASS | UNKNOWN | 89.0 | 6 | 228 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 71 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 240 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011083262972533703 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 72 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 240 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012167146429419518 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 73 | PASS | UNKNOWN | 89.0 | 6 | 240 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9853515625 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 74 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 253 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007858471013605595 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 75 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 253 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 76 | PASS | UNKNOWN | 89.0 | 6 | 253 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8821442127227783 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 77 | SELL | UNKNOWN | 75.0 | 6 | 263 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c7d30607-e33e-4e6e-902a-3fd37223a8de |
| Jogador 6 | 5-4 | 78 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 265 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.011065523140132427 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 79 | PASS | UNKNOWN | 75.0 | 6 | 265 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 80 | BUY | UNKNOWN | 75.0 | 6 | 275 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f2dbe099-e518-4261-b120-9f327b112dcb / -— |
| Jogador 6 | 5-5 | 81 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 272 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008611570112407207 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 82 | PASS | UNKNOWN | 75.0 | 6 | 272 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9853515625 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 83 | SELL | UNKNOWN | 75.0 | 6 | 283 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -f29b0444-8dd6-44a6-9a04-824febf737a0 |
| Jogador 6 | 5-6 | 84 | EQUIP_FROM_INVENTORY | UNKNOWN | 75.0 | 6 | 285 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.011130314320325851 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 285 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.002470974810421467 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 86 | PASS | UNKNOWN | 75.0 | 6 | 285 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 87 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 295 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004689707420766354 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 295 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0004810309037566185 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 89 | PASS | UNKNOWN | 75.0 | 6 | 295 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 90 | EQUIP_FROM_INVENTORY | UNKNOWN | 75.0 | 6 | 305 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.007087084464728832 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 91 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 305 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00042436039075255394 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 92 | PASS | UNKNOWN | 75.0 | 6 | 305 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 93 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 315 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0031194749753922224 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 94 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 315 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004531719721853733 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 95 | BUY | UNKNOWN | 75.0 | 6 | 315 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b311d350-7bab-48ee-9833-0883606b4a2f / -— |
| Jogador 6 | 6-2 | 96 | PASS | UNKNOWN | 75.0 | 6 | 312 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 97 | SELL | UNKNOWN | 75.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b311d350-7bab-48ee-9833-0883606b4a2f |
| Jogador 6 | 6-3 | 98 | BUY | UNKNOWN | 75.0 | 6 | 325 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +2a2b613e-8850-4c70-ab66-bc18356178e8 / -— |
| Jogador 6 | 6-3 | 99 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -4.694498784374446e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 100 | PASS | UNKNOWN | 75.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.8499999046325684 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 101 | SELL | UNKNOWN | 59.0 | 6 | 332 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f2dbe099-e518-4261-b120-9f327b112dcb |
| Jogador 6 | 6-4 | 102 | EQUIP_FROM_INVENTORY | UNKNOWN | 59.0 | 6 | 335 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0007645112928003073 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 103 | EQUIP_FROM_INVENTORY | UNKNOWN | 59.0 | 6 | 335 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0024887281470000744 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 104 | PASS | UNKNOWN | 59.0 | 6 | 335 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 105 | EQUIP_FROM_INVENTORY | UNKNOWN | 59.0 | 6 | 345 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.004883468151092529 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 106 | PASS | UNKNOWN | 59.0 | 6 | 345 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 107 | PASS | UNKNOWN | 59.0 | 6 | 345 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 108 | PASS | UNKNOWN | 59.0 | 6 | 345 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.8499999046325684 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 109 | BUY | UNKNOWN | 43.0 | 7 | 356 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ae9da355-52b7-402c-be6e-41fa1148a550 / -— |
| Jogador 6 | 6-6 | 110 | MOVE_BENCH | UNKNOWN | 43.0 | 7 | 351 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006528799422085285 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 111 | MOVE_BENCH | UNKNOWN | 43.0 | 7 | 351 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001328279497101903 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 112 | BUY | UNKNOWN | 27.0 | 7 | 362 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +46b04fe4-ef4d-4449-94d0-d8bc9660c4e0 / -— |
| Jogador 6 | 6-7 | 113 | MOVE_BENCH | UNKNOWN | 27.0 | 7 | 359 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005467706359922886 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 114 | PASS | UNKNOWN | 27.0 | 7 | 359 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 27.0 | 7 | 370 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007267523556947708 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 116 | MOVE_BENCH | UNKNOWN | 27.0 | 7 | 370 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006552307866513729 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 117 | MOVE_BENCH | UNKNOWN | 27.0 | 7 | 370 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -7.236671422106156e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 118 | PASS | UNKNOWN | 27.0 | 7 | 370 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 119 | MOVE_BENCH | UNKNOWN | 5.0 | 7 | 381 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0054484158754348755 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 120 | MOVE_BENCH | UNKNOWN | 5.0 | 7 | 381 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006552307866513729 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 121 | MOVE_BENCH | UNKNOWN | 5.0 | 7 | 381 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008334221784025431 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 122 | PASS | UNKNOWN | 5.0 | 7 | 381 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.75 | 0.7142857313156128 | +— / -2938180d-94e5-4bb7-832e-baa51f820ba2,2a2b613e-8850-4c70-ab66-bc18356178e8,43da0d73-facd-488b-b856-94e9496a97f9,46b04fe4-ef4d-4449-94d0-d8bc9660c4e0,4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1,698cc451-66f5-4a58-901b-20de596311c9,75005e9c-56d1-48d6-815e-573e489e3dd7,ae9da355-52b7-402c-be6e-41fa1148a550 |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0024299677461385727 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009984687203541398 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d4c65b41-a22a-4d60-8a70-547d539e4903 / -— |
| Jogador 7 | 1-4 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014700964093208313 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +de82e676-8d8b-4437-958e-a8398a3cfade / -— |
| Jogador 7 | 2-1 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0012946762144565582 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002631946001201868 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 14 | BUY | UNKNOWN | 95.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +0cf5c315-d2f3-4854-a95b-07912b83ea81 / -— |
| Jogador 7 | 2-2 | 15 | BUY | UNKNOWN | 95.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +80050756-f952-4311-8412-ecfa6a59fe25 / -— |
| Jogador 7 | 2-2 | 16 | PASS | UNKNOWN | 95.0 | 4 | 6 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 17 | BUY | UNKNOWN | 89.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +3ffefe44-52ff-4118-83fb-ae8237b6caa0 / -— |
| Jogador 7 | 2-3 | 18 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0032072884496301413 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 19 | PASS | UNKNOWN | 89.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4799489974975586 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 20 | BUY | UNKNOWN | 83.0 | 4 | 15 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +fb7c0635-9f86-4c1e-b354-37372f84d656 / -— |
| Jogador 7 | 2-4 | 21 | PASS | UNKNOWN | 83.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 22 | BUY | UNKNOWN | 83.0 | 4 | 19 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +599caeca-96ef-4308-b6cd-f65b005879e2 / -— |
| Jogador 7 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 83.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005565892904996872 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 24 | PASS | UNKNOWN | 83.0 | 4 | 17 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.4621171951293945 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 25 | BUY | UNKNOWN | 83.0 | 5 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6c691ca5-c042-46de-8d64-493514f2d793 / -— |
| Jogador 7 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 21 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000350501126376912 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 27 | PASS | UNKNOWN | 83.0 | 5 | 21 | 2 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 28 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 28 | 2 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005667264573276043 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 28 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011771686375141144 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 30 | PASS | UNKNOWN | 77.0 | 5 | 28 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 31 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 35 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002343268133699894 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 35 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01271219551563263 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 33 | PASS | UNKNOWN | 77.0 | 5 | 35 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 34 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 44 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005590757820755243 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 35 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 44 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 36 | PASS | UNKNOWN | 77.0 | 5 | 44 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 37 | SELL | UNKNOWN | 67.0 | 5 | 53 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d4c65b41-a22a-4d60-8a70-547d539e4903 |
| Jogador 7 | 3-3 | 38 | PASS | UNKNOWN | 67.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 39 | SELL | UNKNOWN | 57.0 | 5 | 65 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -80050756-f952-4311-8412-ecfa6a59fe25 |
| Jogador 7 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 66 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005590757820755243 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 41 | PASS | UNKNOWN | 57.0 | 5 | 66 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 42 | SELL | UNKNOWN | 57.0 | 5 | 77 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -599caeca-96ef-4308-b6cd-f65b005879e2 |
| Jogador 7 | 3-5 | 43 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 79 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01271219551563263 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 44 | PASS | UNKNOWN | 57.0 | 5 | 79 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 45 | SELL | UNKNOWN | 47.0 | 5 | 90 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b21d3fc8-71ce-4669-b0ba-931c6e11cb69 |
| Jogador 7 | 3-6 | 46 | MOVE_BENCH | UNKNOWN | 47.0 | 5 | 91 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0041345879435539246 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 47 | PASS | UNKNOWN | 47.0 | 5 | 91 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 48 | SELL | UNKNOWN | 37.0 | 5 | 102 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -42edb83f-b613-45e2-95e2-d603ddf9d104 |
| Jogador 7 | 3-7 | 49 | PASS | UNKNOWN | 37.0 | 5 | 104 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 50 | SELL | UNKNOWN | 37.0 | 5 | 115 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -fb7c0635-9f86-4c1e-b354-37372f84d656 |
| Jogador 7 | 4-1 | 51 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 5 | 118 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0013376312563195825 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 52 | PASS | UNKNOWN | 37.0 | 5 | 118 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0004990100860596 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 53 | BUY | UNKNOWN | 37.0 | 6 | 129 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0803068a-0141-4e75-ab81-12bb13986025 / -— |
| Jogador 7 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 127 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0065732551738619804 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 55 | PASS | UNKNOWN | 37.0 | 6 | 127 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 56 | BUY | UNKNOWN | 37.0 | 6 | 139 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +80c51b33-0a85-4f21-a797-9551aa10760f / -— |
| Jogador 7 | 4-3 | 57 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 135 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00224809511564672 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 58 | PASS | UNKNOWN | 37.0 | 6 | 135 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.983654499053955 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 59 | BUY | UNKNOWN | 37.0 | 6 | 147 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +2530bb2a-8b40-4f0b-a49c-f13fe67fbca4 / -— |
| Jogador 7 | 4-4 | 60 | PASS | UNKNOWN | 37.0 | 6 | 145 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 61 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 156 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0054036458022892475 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 62 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 156 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005051958723925054 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 63 | PASS | UNKNOWN | 37.0 | 6 | 156 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 64 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 168 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 9.116113506024703e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 65 | PASS | UNKNOWN | 37.0 | 6 | 168 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 66 | SELL | UNKNOWN | 37.0 | 6 | 179 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2530bb2a-8b40-4f0b-a49c-f13fe67fbca4 |
| Jogador 7 | 4-7 | 67 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 181 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0027436751406639814 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 68 | PASS | UNKNOWN | 37.0 | 6 | 181 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 69 | SELL | UNKNOWN | 37.0 | 6 | 192 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0803068a-0141-4e75-ab81-12bb13986025 |
| Jogador 7 | 5-1 | 70 | PASS | UNKNOWN | 37.0 | 6 | 194 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.935351610183716 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 71 | BUY | UNKNOWN | 37.0 | 6 | 207 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b2566e66-ba8b-4ec9-9875-e08ce45cd7a1 / -— |
| Jogador 7 | 5-2 | 72 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 204 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002589945215731859 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 73 | PASS | UNKNOWN | 37.0 | 6 | 204 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 74 | SELL | UNKNOWN | 37.0 | 6 | 218 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6c691ca5-c042-46de-8d64-493514f2d793 |
| Jogador 7 | 5-3 | 75 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 221 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008091371273621917 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 76 | PASS | UNKNOWN | 37.0 | 6 | 221 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0353517532348633 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 77 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 235 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0001868635881692171 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 78 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 235 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0015294067561626434 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 79 | PASS | UNKNOWN | 37.0 | 6 | 235 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 248 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0015294067561626434 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 248 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0018636099994182587 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 82 | PASS | UNKNOWN | 37.0 | 6 | 248 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0353517532348633 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 83 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 262 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0019146604463458061 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 84 | BUY | UNKNOWN | 37.0 | 6 | 262 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7de5aac5-85d7-4add-b5a7-1c89be9d7e40 / -— |
| Jogador 7 | 5-6 | 85 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 259 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0059995525516569614 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 86 | PASS | UNKNOWN | 37.0 | 6 | 259 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9617230892181396 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 87 | SELL | UNKNOWN | 37.0 | 6 | 273 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b2566e66-ba8b-4ec9-9875-e08ce45cd7a1 |
| Jogador 7 | 5-7 | 88 | BUY | UNKNOWN | 37.0 | 6 | 276 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0a29573e-2a7b-4719-9b6e-49c2f476bc04 / -— |
| Jogador 7 | 5-7 | 89 | PASS | UNKNOWN | 37.0 | 6 | 273 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 90 | EQUIP_FROM_INVENTORY | UNKNOWN | 37.0 | 6 | 286 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.00019442185293883085 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 91 | SELL | UNKNOWN | 37.0 | 6 | 286 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0a29573e-2a7b-4719-9b6e-49c2f476bc04 |
| Jogador 7 | 6-1 | 92 | PASS | UNKNOWN | 37.0 | 6 | 289 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 3.00514817237854 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 93 | EQUIP_FROM_INVENTORY | UNKNOWN | 37.0 | 6 | 303 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0021944218315184116 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 94 | BUY | UNKNOWN | 37.0 | 6 | 303 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1f349179-be2a-4738-bda1-072f7fae2147 / -— |
| Jogador 7 | 6-2 | 95 | SELL | UNKNOWN | 37.0 | 6 | 300 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -1f349179-be2a-4738-bda1-072f7fae2147 |
| Jogador 7 | 6-2 | 96 | PASS | UNKNOWN | 37.0 | 6 | 303 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 3.0716686248779297 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 97 | PASS | UNKNOWN | 37.0 | 6 | 317 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 98 | PASS | UNKNOWN | 37.0 | 6 | 317 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 99 | PASS | UNKNOWN | 37.0 | 6 | 317 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 100 | PASS | UNKNOWN | 37.0 | 6 | 317 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 3.0216686725616455 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 101 | PASS | UNKNOWN | 37.0 | 6 | 331 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006016632076352835 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 102 | PASS | UNKNOWN | 37.0 | 6 | 331 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 103 | PASS | UNKNOWN | 37.0 | 6 | 331 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 104 | PASS | UNKNOWN | 37.0 | 6 | 331 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 105 | PASS | UNKNOWN | 37.0 | 6 | 344 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 106 | PASS | UNKNOWN | 37.0 | 6 | 344 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 107 | PASS | UNKNOWN | 37.0 | 6 | 344 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 108 | PASS | UNKNOWN | 37.0 | 6 | 344 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 3.0216686725616455 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 109 | BUY | UNKNOWN | 37.0 | 7 | 358 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +00497e43-57ef-4c25-a34b-0be0155bb92d / -— |
| Jogador 7 | 6-6 | 110 | MOVE_BENCH | UNKNOWN | 37.0 | 7 | 355 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0045251911506056786 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 111 | PASS | UNKNOWN | 37.0 | 7 | 355 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 3.0716686248779297 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 112 | BUY | UNKNOWN | 37.0 | 7 | 369 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d47034a1-8b51-4b82-b1b4-5f2aee8f959a / -— |
| Jogador 7 | 6-7 | 113 | MOVE_BENCH | UNKNOWN | 37.0 | 7 | 366 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.016187015920877457 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 114 | PASS | UNKNOWN | 37.0 | 7 | 366 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 115 | BUY | UNKNOWN | 37.0 | 7 | 379 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +249d7b90-0660-4e4f-885a-7791c1cac21a / -— |
| Jogador 7 | 7-1 | 116 | EQUIP_FROM_INVENTORY | UNKNOWN | 37.0 | 7 | 375 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0035788787063211203 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 117 | MOVE_BENCH | UNKNOWN | 37.0 | 7 | 375 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00028677540831267834 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 118 | PASS | UNKNOWN | 37.0 | 7 | 375 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.1257431507110596 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 119 | BUY | UNKNOWN | 37.0 | 7 | 389 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +bfff6629-3ccc-4136-82a4-319a2fc5350e / -— |
| Jogador 7 | 7-2 | 120 | MOVE_BENCH | UNKNOWN | 37.0 | 7 | 385 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -8.912164872754147e-08 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 121 | MOVE_BENCH | UNKNOWN | 37.0 | 7 | 385 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0002866862923838198 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 122 | PASS | UNKNOWN | 37.0 | 7 | 385 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9640276432037354 | 1.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +64afe66e-d5a9-466c-a4ff-9d32c9f153ce / -— |
| Jogador 8 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00020639770082198083 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a349fd40-8d8c-4de8-9ff0-b3263fd120bc / -— |
| Jogador 8 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0004086972330696881 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 7 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 8 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +64f24363-3325-4538-972e-a6d8260b3787 / -— |
| Jogador 8 | 1-4 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017217079177498817 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 10 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 11 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a524fad3-c7d3-4fa7-9c62-1803c8e7c865 / -— |
| Jogador 8 | 2-1 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013743037357926369 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005767060909420252 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014124968089163303 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 12 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022110335994511843 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 16 | PASS | UNKNOWN | 100.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 17 | BUY | UNKNOWN | 94.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +b280845c-ba0a-4ef6-95ae-eae11f4882a1 / -— |
| Jogador 8 | 2-3 | 18 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 15 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010332845151424408 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 19 | PASS | UNKNOWN | 94.0 | 4 | 15 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 20 | BUY | UNKNOWN | 94.0 | 4 | 22 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +7915a339-3bda-4275-80ae-9941370ea609 / -— |
| Jogador 8 | 2-4 | 21 | PASS | UNKNOWN | 94.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 22 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -7.969529178808443e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 23 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012340693734586239 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 24 | PASS | UNKNOWN | 94.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4799489974975586 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 25 | BUY | UNKNOWN | 88.0 | 5 | 32 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +6a3fff4b-0ae4-4f8f-b64e-c55868db57b2 / -— |
| Jogador 8 | 2-6 | 26 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 29 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011497209779918194 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 27 | PASS | UNKNOWN | 88.0 | 5 | 29 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6355020999908447 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 28 | BUY | UNKNOWN | 81.0 | 5 | 37 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +57903c42-49ca-43e1-8f86-42429c189fb5 / -— |
| Jogador 8 | 2-7 | 29 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 34 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007526750676333904 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 30 | PASS | UNKNOWN | 81.0 | 5 | 34 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 31 | BUY | UNKNOWN | 81.0 | 5 | 43 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +4d995451-2e5c-43c2-93f0-22e074e35ab2 / -— |
| Jogador 8 | 3-1 | 32 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 39 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007829383248463273 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 33 | PASS | UNKNOWN | 81.0 | 5 | 39 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 34 | BUY | UNKNOWN | 71.0 | 5 | 48 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4ac49c80-f0c3-47ae-a031-96928d244e13 / -— |
| Jogador 8 | 3-2 | 35 | MOVE_BENCH | UNKNOWN | 71.0 | 5 | 44 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01435863133519888 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 36 | PASS | UNKNOWN | 71.0 | 5 | 44 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 37 | SELL | UNKNOWN | 60.0 | 5 | 54 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -64afe66e-d5a9-466c-a4ff-9d32c9f153ce |
| Jogador 8 | 3-3 | 38 | PASS | UNKNOWN | 60.0 | 5 | 55 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 39 | SELL | UNKNOWN | 60.0 | 5 | 66 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7915a339-3bda-4275-80ae-9941370ea609 |
| Jogador 8 | 3-4 | 40 | MOVE_BENCH | UNKNOWN | 60.0 | 5 | 69 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008138834498822689 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 41 | PASS | UNKNOWN | 60.0 | 5 | 69 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 42 | SELL | UNKNOWN | 60.0 | 5 | 79 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a349fd40-8d8c-4de8-9ff0-b3263fd120bc |
| Jogador 8 | 3-5 | 43 | MOVE_BENCH | UNKNOWN | 60.0 | 5 | 80 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014707470312714577 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 44 | PASS | UNKNOWN | 60.0 | 5 | 80 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 45 | SELL | UNKNOWN | 50.0 | 5 | 90 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a524fad3-c7d3-4fa7-9c62-1803c8e7c865 |
| Jogador 8 | 3-6 | 46 | MOVE_BENCH | UNKNOWN | 50.0 | 5 | 92 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006246490869671106 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 47 | PASS | UNKNOWN | 50.0 | 5 | 92 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 48 | SELL | UNKNOWN | 50.0 | 5 | 103 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -57903c42-49ca-43e1-8f86-42429c189fb5 |
| Jogador 8 | 3-7 | 49 | PASS | UNKNOWN | 50.0 | 5 | 106 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 50 | SELL | UNKNOWN | 50.0 | 5 | 116 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4ac49c80-f0c3-47ae-a031-96928d244e13 |
| Jogador 8 | 4-1 | 51 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 5 | 120 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00245321961119771 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 52 | PASS | UNKNOWN | 50.0 | 5 | 120 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 53 | BUY | UNKNOWN | 38.0 | 6 | 130 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +08a36d54-bb5c-48a6-afb1-e0f9943bf069 / -— |
| Jogador 8 | 4-2 | 54 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 126 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00339111196808517 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 55 | PASS | UNKNOWN | 38.0 | 6 | 126 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 56 | BUY | UNKNOWN | 38.0 | 6 | 137 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1fa69553-5270-4459-986b-600f748711b7 / -— |
| Jogador 8 | 4-3 | 57 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 134 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0057432581670582294 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 58 | PASS | UNKNOWN | 38.0 | 6 | 134 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8140368461608887 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 59 | BUY | UNKNOWN | 26.0 | 6 | 144 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7b49fb38-6e0e-4a72-a2ce-0527827d36a6 / -— |
| Jogador 8 | 4-4 | 60 | PASS | UNKNOWN | 26.0 | 6 | 142 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 61 | BUY | UNKNOWN | 26.0 | 6 | 152 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8aa832ec-4c09-43bd-ae21-baf7268e468d / -— |
| Jogador 8 | 4-5 | 62 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 150 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01534291822463274 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 63 | PASS | UNKNOWN | 26.0 | 6 | 150 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7640366554260254 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 64 | SELL | UNKNOWN | 14.0 | 6 | 161 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8aa832ec-4c09-43bd-ae21-baf7268e468d |
| Jogador 8 | 4-6 | 65 | PASS | UNKNOWN | 14.0 | 6 | 163 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 66 | SELL | UNKNOWN | 2.0 | 6 | 174 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -1fa69553-5270-4459-986b-600f748711b7 |
| Jogador 8 | 4-7 | 67 | MOVE_BENCH | UNKNOWN | 2.0 | 6 | 177 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.021593518555164337 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 68 | PASS | UNKNOWN | 2.0 | 6 | 177 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 69 | SELL | UNKNOWN | 2.0 | 6 | 188 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7b49fb38-6e0e-4a72-a2ce-0527827d36a6 |
| Jogador 8 | 5-1 | 70 | PASS | UNKNOWN | 2.0 | 6 | 190 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.78214430809021 | -0.7142857313156128 | +— / -0832c739-e0cc-4b9d-9f18-a4dbfa570a02,08a36d54-bb5c-48a6-afb1-e0f9943bf069,4d995451-2e5c-43c2-93f0-22e074e35ab2,64f24363-3325-4538-972e-a6d8260b3787,6a3fff4b-0ae4-4f8f-b64e-c55868db57b2,b280845c-ba0a-4ef6-95ae-eae11f4882a1 |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 46 | 49 | 29 | 1 | 0 | 0 | 0 | 0 | 203 | 28.0 |
- Jogador 1 — gasto por ação: BUY: 49g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 20g, stage 3: 4g, stage 4: 20g, stage 5: 0g
| Jogador 2 | 62 | 42 | 29 | 1 | 0 | 0 | 0 | 0 | 300 | 28.0 |
- Jogador 2 — gasto por ação: BUY: 42g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 5g, stage 2: 19g, stage 3: 3g, stage 4: 8g, stage 5: 7g, stage 6: 0g
| Jogador 3 | 48 | 51 | 26 | 3 | 0 | 0 | 0 | 0 | 198 | 26.0 |
- Jogador 3 — gasto por ação: BUY: 51g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 5g, stage 2: 23g, stage 3: 3g, stage 4: 18g, stage 5: 2g
| Jogador 4 | 40 | 38 | 12 | 1 | 0 | 0 | 0 | 0 | 146 | 20.0 |
- Jogador 4 — gasto por ação: BUY: 38g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 6g, stage 2: 20g, stage 3: 2g, stage 4: 10g
| Jogador 5 | 52 | 33 | 19 | 1 | 0 | 0 | 0 | 0 | 239 | 26.0 |
- Jogador 5 — gasto por ação: BUY: 33g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 6g, stage 2: 10g, stage 3: 4g, stage 4: 11g, stage 5: 2g
| Jogador 6 | 81 | 40 | 18 | 2 | 0 | 0 | 0 | 0 | 381 | 40.0 |
- Jogador 6 — gasto por ação: BUY: 40g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 6g, stage 2: 17g, stage 3: 0g, stage 4: 0g, stage 5: 3g, stage 6: 14g, stage 7: 0g
| Jogador 7 | 81 | 55 | 26 | 2 | 0 | 0 | 0 | 0 | 385 | 38.0 |
- Jogador 7 — gasto por ação: BUY: 55g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 17g, stage 3: 0g, stage 4: 8g, stage 5: 9g, stage 6: 9g, stage 7: 8g
| Jogador 8 | 44 | 36 | 21 | 3 | 0 | 0 | 0 | 0 | 190 | 32.0 |
- Jogador 8 — gasto por ação: BUY: 36g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 3g, stage 2: 14g, stage 3: 8g, stage 4: 11g, stage 5: 0g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 0 |
| Jogador 2 | 0 | 0 |
| Jogador 3 | 0 | 0 |
| Jogador 4 | 0 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 0 | 0 |
| Jogador 7 | 0 | 9 |
- Jogador 7 · 6-3 · step 97: PASS com 317g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 98: PASS com 317g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 99: PASS com 317g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 101: PASS com 331g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 102: PASS com 331g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 103: PASS com 331g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 105: PASS com 344g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 106: PASS com 344g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 107: PASS com 344g, HP 37, nível 6/8 (UNKNOWN).
| Jogador 8 | 0 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 46 | 12 | 10 | 24 | 0.0117 | -0.5490 | 0.0024 | 0.3311 | 0.0093 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0200 (21 ações), CRAFT_AND_EQUIP: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0657 (10 ações), SELL: Δ 0.0231 (13 ações)
| Jogador 2 | 62 | 18 | 11 | 33 | 0.0153 | -0.1962 | 0.0182 | 0.3665 | -0.0029 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0035 (17 ações), CRAFT_AND_EQUIP: Δ 0.0685 (6 ações), EQUIP_FROM_INVENTORY: Δ 0.1503 (2 ações), MOVE_BENCH: Δ 0.0110 (25 ações), SELL: Δ 0.0019 (12 ações)
| Jogador 3 | 48 | 8 | 15 | 25 | 0.0032 | -0.1887 | 0.0001 | 0.1276 | 0.0031 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0270 (20 ações), CRAFT_AND_EQUIP: Δ 0.0647 (3 ações), MOVE_BENCH: Δ 0.0343 (11 ações), PASS: Δ 0.0000 (3 ações), SELL: Δ 0.0109 (11 ações)
| Jogador 4 | 40 | 8 | 15 | 17 | 0.0025 | -0.5160 | -0.0081 | 0.3782 | 0.0106 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0200 (18 ações), MOVE_BENCH: Δ 0.0227 (15 ações), SELL: Δ 0.0171 (7 ações)
| Jogador 5 | 52 | 18 | 15 | 19 | 0.0119 | -0.1113 | 0.0051 | 0.3030 | 0.0068 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0129 (15 ações), CRAFT_AND_EQUIP: Δ 0.0245 (4 ações), EQUIP_FROM_INVENTORY: Δ 0.1110 (4 ações), MOVE_BENCH: Δ 0.0065 (23 ações), SELL: Δ 0.0200 (6 ações)
| Jogador 6 | 81 | 27 | 23 | 31 | 0.0090 | -0.4821 | 0.0114 | 0.4971 | -0.0023 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0043 (14 ações), CRAFT_AND_EQUIP: Δ 0.0587 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0696 (6 ações), MOVE_BENCH: Δ -0.0035 (45 ações), PASS: Δ 0.0000 (2 ações), SELL: Δ 0.0171 (7 ações)
| Jogador 7 | 81 | 17 | 14 | 50 | 0.0077 | -0.0523 | 0.0051 | 0.1878 | 0.0026 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0086 (21 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (3 ações), MOVE_BENCH: Δ 0.0278 (29 ações), PASS: Δ 0.0000 (9 ações), SELL: Δ 0.0000 (12 ações)
| Jogador 8 | 44 | 14 | 12 | 18 | 0.0174 | -0.1028 | 0.0153 | 0.2406 | 0.0021 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0214 (14 ações), CRAFT_AND_EQUIP: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0502 (20 ações), SELL: Δ 0.0067 (9 ações)
- Jogador 1 — rounds avaliados: 27; correlação estrutural/combate: 0.102; posicional/combate: -0.150.
- Jogador 1 — combate positive: score estrutural prévio -0.524
  score posicional prévio 0.309
- Jogador 1 — combate negative: score estrutural prévio -0.553
  score posicional prévio 0.339
- Jogador 2 — rounds avaliados: 34; correlação estrutural/combate: -0.385; posicional/combate: -0.107.
- Jogador 2 — combate positive: score estrutural prévio -0.291
  score posicional prévio 0.352
- Jogador 2 — combate negative: score estrutural prévio -0.037
  score posicional prévio 0.391
- Jogador 3 — rounds avaliados: 28; correlação estrutural/combate: 0.105; posicional/combate: 0.092.
- Jogador 3 — combate positive: score estrutural prévio -0.186
  score posicional prévio 0.139
- Jogador 3 — combate negative: score estrutural prévio -0.228
  score posicional prévio 0.131
- Jogador 4 — rounds avaliados: 23; correlação estrutural/combate: 0.409; posicional/combate: -0.410.
- Jogador 4 — combate positive: score estrutural prévio -0.448
  score posicional prévio 0.329
- Jogador 4 — combate negative: score estrutural prévio -0.693
  score posicional prévio 0.434
- Jogador 5 — rounds avaliados: 30; correlação estrutural/combate: 0.121; posicional/combate: -0.092.
- Jogador 5 — combate positive: score estrutural prévio -0.091
  score posicional prévio 0.294
- Jogador 5 — combate negative: score estrutural prévio -0.173
  score posicional prévio 0.317
- Jogador 6 — rounds avaliados: 41; correlação estrutural/combate: -0.420; posicional/combate: 0.318.
- Jogador 6 — combate positive: score estrutural prévio -0.734
  score posicional prévio 0.538
- Jogador 6 — combate negative: score estrutural prévio -0.260
  score posicional prévio 0.450
- Jogador 7 — rounds avaliados: 41; correlação estrutural/combate: 0.398; posicional/combate: 0.179.
- Jogador 7 — combate positive: score estrutural prévio -0.010
  score posicional prévio 0.207
- Jogador 7 — combate negative: score estrutural prévio -0.153
  score posicional prévio 0.176
- Jogador 8 — rounds avaliados: 26; correlação estrutural/combate: -0.239; posicional/combate: -0.239.
- Jogador 8 — combate positive: score estrutural prévio -0.203
  score posicional prévio 0.224
- Jogador 8 — combate negative: score estrutural prévio 0.018
  score posicional prévio 0.269

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | OK (72) | 1 | 1 | 0 | 10 | 2 | 0 |
- Jogador 1 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 95 | OK (95) | 7 | 0 | 0 | 2 | 7 | 1 |
- Jogador 2 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_LastWhisper, TFT_Item_Leviathan; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 6 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 75 | OK (75) | 1 | 2 | 0 | 8 | 3 | 0 |
- Jogador 3 — IDs equipados observados: TFT_Item_GargoyleStoneplate, TFT_Item_GuardianAngel, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 62 | OK (62) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 4 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 4 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 5 | 81 | OK (81) | 4 | 0 | 0 | 6 | 4 | 2 |
- Jogador 5 — IDs equipados observados: TFT_Item_GargoyleStoneplate, TFT_Item_Leviathan, TFT_Item_MadredsBloodrazor; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 4 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 6 | 121 | OK (121) | 9 | 0 | 0 | 0 | 9 | 3 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemRapidfire, DA_18_EmblemSpellweaver, TFT_Item_Bloodthirster, TFT_Item_BlueBuff, TFT_Item_Deathblade, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_Morellonomicon; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 122 | OK (122) | 9 | 0 | 0 | 0 | 9 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_Leviathan, TFT_Item_SpectralGauntlet, TFT_Item_StatikkShiv; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 69 | OK (69) | 1 | 0 | 0 | 12 | 1 | 0 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 1 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.234 | 0.000 |
| Jogador 1 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.057 | 0.000 |
| Jogador 1 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.017 | 0.000 |
| Jogador 1 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 1 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | 0.000 | 0.000 |
| Jogador 1 | 2-1 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 11% → 14% | 6 → 8 | 3 | 4 → 4 | -0.023 | -0.791 |
| Jogador 1 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 14% → 14% | 8 → 9 | 5 | 4 → 4 | -0.020 | -0.807 |
| Jogador 1 | 2-3 | 3 | 0.000 | 8.000 | 0 → 0 | 1 → 3 | 14% → 14% | 9 → 11 | 4 | 4 → 4 | -0.020 | -0.843 |
| Jogador 1 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 3 → 3 | 14% → 14% | 11 → 14 | 3 | 4 → 4 | 0.000 | 0.000 |
| Jogador 1 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 3 → 3 | 14% → 14% | 14 → 18 | 3 | 4 → 5 | -0.019 | -0.807 |
| Jogador 1 | 2-6 | 3 | 6.000 | -6.000 | 0 → 0 | 3 → 3 | 14% → 18% | 18 → 26 | 0 | 5 → 5 | -0.039 | -0.810 |
| Jogador 1 | 2-7 | 3 | -2.000 | 6.000 | 0 → 0 | 3 → 3 | 18% → 18% | 26 → 33 | 2 | 5 → 5 | -0.022 | 0.000 |
| Jogador 1 | 3-1 | 3 | 2.000 | -2.000 | 0 → 0 | 3 → 3 | 18% → 18% | 33 → 44 | 0 | 5 → 5 | 0.022 | -0.878 |
| Jogador 1 | 3-2 | 3 | 0.000 | 6.000 | 0 → 0 | 3 → 3 | 18% → 18% | 44 → 53 | 4 | 5 → 5 | -0.020 | -0.861 |
| Jogador 1 | 3-3 | 2 | 0.000 | -2.000 | 0 → 0 | 3 → 3 | 18% → 18% | 53 → 67 | 0 | 5 → 5 | 0.000 | -1.341 |
| Jogador 1 | 3-4 | 3 | 0.000 | -8.000 | 0 → 0 | 3 → 2 | 18% → 18% | 67 → 84 | 0 | 5 → 5 | 0.020 | 0.000 |
| Jogador 1 | 3-5 | 3 | 0.000 | -8.000 | 0 → 0 | 2 → 2 | 18% → 18% | 84 → 99 | 0 | 5 → 5 | 0.020 | 0.905 |
| Jogador 1 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 2 → 1 | 18% → 18% | 99 → 111 | 0 | 5 → 5 | 0.000 | -0.862 |
| Jogador 1 | 3-7 | 2 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 111 → 124 | 0 | 5 → 5 | 0.030 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | -14.000 | 0 → 0 | 1 → 1 | 18% → 18% | 124 → 142 | 0 | 5 → 6 | 0.040 | -0.908 |
| Jogador 1 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 142 → 150 | 3 | 6 → 6 | -0.009 | -0.875 |
| Jogador 1 | 4-3 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 21% → 21% | 150 → 156 | 5 | 6 → 6 | 0.000 | 1.011 |
| Jogador 1 | 4-4 | 2 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 156 → 164 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 4-5 | 3 | 0.000 | 8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 164 → 172 | 4 | 6 → 6 | 0.000 | 0.933 |
| Jogador 1 | 4-6 | 2 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 172 → 179 | 3 | 6 → 6 | 0.000 | -1.338 |
| Jogador 1 | 4-7 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 179 → 188 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 5-1 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 188 → 200 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 5-2 | 3 | -22.000 | -26.000 | 0 → 0 | 1 → 0 | 21% → 0% | 200 → 203 | 0 | 6 → 6 | 0.055 | -0.967 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 18, PAIR_POTENTIAL: 3; mudanças de composição: 0; posicionamento melhorou em 12 ações e piorou em 13.
- Jogador 1 — estado final: ouro 203, nível 6, vida 1.0, colocação 6.
| Jogador 2 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.093 | 0.000 |
| Jogador 2 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.108 | 0.000 |
| Jogador 2 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.012 | 0.000 |
| Jogador 2 | 1-4 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.140 | 0.000 |
| Jogador 2 | 2-1 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 9 | 3 | 4 → 4 | 0.134 | 0.837 |
| Jogador 2 | 2-2 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 9 → 14 | 2 | 4 → 4 | -0.145 | 0.854 |
| Jogador 2 | 2-3 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 19 | 3 | 4 → 4 | 0.014 | 0.896 |
| Jogador 2 | 2-4 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 24 | 2 | 4 → 4 | 0.000 | 0.000 |
| Jogador 2 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 30 | 3 | 4 → 5 | 0.007 | 0.879 |
| Jogador 2 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 30 → 37 | 3 | 5 → 5 | 0.003 | 0.846 |
| Jogador 2 | 2-7 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 37 → 44 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 3-1 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 44 → 51 | 2 | 5 → 5 | 0.032 | -0.862 |
| Jogador 2 | 3-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 51 → 61 | 1 | 5 → 5 | 0.142 | 0.983 |
| Jogador 2 | 3-3 | 2 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 61 → 74 | 0 | 5 → 5 | 0.000 | 1.431 |
| Jogador 2 | 3-4 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 74 → 86 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 3-5 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 86 → 100 | 0 | 5 → 5 | -0.142 | 0.937 |
| Jogador 2 | 3-6 | 3 | 0.000 | -12.000 | 0 → 0 | 0 → 0 | 18% → 18% | 100 → 118 | 0 | 5 → 5 | 0.008 | 0.954 |
| Jogador 2 | 3-7 | 2 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 118 → 132 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 4-1 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 132 → 148 | 0 | 5 → 6 | 0.015 | 0.950 |
| Jogador 2 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 148 → 155 | 3 | 6 → 6 | 0.006 | -0.892 |
| Jogador 2 | 4-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 155 → 163 | 3 | 6 → 6 | -0.010 | -0.892 |
| Jogador 2 | 4-4 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 1 | 21% → 21% | 163 → 172 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 4-5 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 172 → 183 | 0 | 6 → 6 | 0.004 | -0.875 |
| Jogador 2 | 4-6 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 183 → 194 | 0 | 6 → 6 | -0.005 | 1.425 |
| Jogador 2 | 4-7 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 194 → 204 | 0 | 6 → 6 | 0.004 | 0.000 |
| Jogador 2 | 5-1 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 0 | 21% → 21% | 204 → 218 | 0 | 6 → 6 | 0.000 | 1.468 |
| Jogador 2 | 5-2 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 218 → 233 | 0 | 6 → 6 | -0.004 | 0.985 |
| Jogador 2 | 5-3 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 233 → 247 | 0 | 6 → 6 | 0.000 | 0.985 |
| Jogador 2 | 5-4 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 247 → 254 | 4 | 6 → 6 | 0.144 | 0.000 |
| Jogador 2 | 5-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 254 → 267 | 0 | 6 → 6 | 0.100 | -0.944 |
| Jogador 2 | 5-6 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 267 → 275 | 3 | 6 → 6 | -0.104 | -0.700 |
| Jogador 2 | 5-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 275 → 289 | 0 | 6 → 6 | 0.137 | 0.000 |
| Jogador 2 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 289 → 300 | 0 | 6 → 6 | 0.000 | -0.950 |
| Jogador 2 | 6-2 | 4 | -28.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 300 → 300 | 0 | 6 → 6 | -0.193 | -0.725 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 16, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 14.
- Jogador 2 — estado final: ouro 300, nível 6, vida 16.0, colocação 3.
| Jogador 3 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 3 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.158 | 0.000 |
| Jogador 3 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 3 | 1-4 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.163 | 0.000 |
| Jogador 3 | 2-1 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 7 | 4 | 4 → 4 | -0.007 | -0.860 |
| Jogador 3 | 2-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.137 | 0.862 |
| Jogador 3 | 2-3 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 12 | 5 | 4 → 4 | -0.020 | 0.862 |
| Jogador 3 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 15 | 3 | 4 → 4 | 0.000 | 0.000 |
| Jogador 3 | 2-5 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 20 | 3 | 4 → 5 | -0.007 | 0.879 |
| Jogador 3 | 2-6 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 20 → 24 | 2 | 5 → 5 | -0.024 | -0.793 |
| Jogador 3 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 1 | 18% → 18% | 24 → 28 | 3 | 5 → 5 | -0.014 | 0.000 |
| Jogador 3 | 3-1 | 3 | 4.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 28 → 33 | 3 | 5 → 5 | -0.025 | 0.937 |
| Jogador 3 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 33 → 43 | 0 | 5 → 5 | 0.000 | 0.921 |
| Jogador 3 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 43 → 54 | 0 | 5 → 5 | 0.000 | 1.450 |
| Jogador 3 | 3-4 | 3 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 54 → 66 | 0 | 5 → 5 | -0.018 | 0.000 |
| Jogador 3 | 3-5 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 66 → 80 | 0 | 5 → 5 | -0.003 | 0.937 |
| Jogador 3 | 3-6 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 80 → 94 | 0 | 5 → 5 | 0.000 | -0.894 |
| Jogador 3 | 3-7 | 2 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 94 → 107 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 18% → 18% | 107 → 124 | 0 | 5 → 6 | 0.000 | -0.892 |
| Jogador 3 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 124 → 132 | 3 | 6 → 6 | 0.000 | 0.978 |
| Jogador 3 | 4-3 | 3 | 0.000 | 8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 132 → 138 | 4 | 6 → 6 | 0.065 | -0.905 |
| Jogador 3 | 4-4 | 2 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 138 → 145 | 3 | 6 → 6 | -0.030 | 0.000 |
| Jogador 3 | 4-5 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 145 → 153 | 3 | 6 → 6 | -0.020 | 0.995 |
| Jogador 3 | 4-6 | 2 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 153 → 160 | 3 | 6 → 6 | 0.000 | -1.363 |
| Jogador 3 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 160 → 170 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 5-1 | 2 | 0.000 | 4.000 | 0 → 0 | 1 → 2 | 21% → 21% | 170 → 179 | 2 | 6 → 6 | 0.000 | -1.450 |
| Jogador 3 | 5-2 | 3 | 0.000 | -10.000 | 0 → 0 | 2 → 1 | 21% → 21% | 179 → 195 | 0 | 6 → 6 | 0.020 | -0.933 |
| Jogador 3 | 5-3 | 3 | -26.000 | -32.000 | 0 → 0 | 1 → 0 | 21% → 0% | 195 → 198 | 0 | 6 → 6 | 0.012 | -0.933 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 18, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 9 ações e piorou em 18.
- Jogador 3 — estado final: ouro 198, nível 6, vida 14.0, colocação 5.
| Jogador 4 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.155 | 0.000 |
| Jogador 4 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.135 | 0.000 |
| Jogador 4 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.039 | 0.000 |
| Jogador 4 | 1-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 5 | 3 | 3 → 4 | 0.005 | 0.000 |
| Jogador 4 | 2-1 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 14% | 5 → 8 | 3 | 4 → 4 | -0.033 | 0.837 |
| Jogador 4 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 14% → 14% | 8 → 8 | 5 | 4 → 4 | -0.040 | -0.807 |
| Jogador 4 | 2-3 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 14% → 14% | 8 → 11 | 3 | 4 → 4 | 0.000 | -0.791 |
| Jogador 4 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 14% → 14% | 11 → 14 | 3 | 4 → 4 | -0.030 | 0.000 |
| Jogador 4 | 2-5 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 14% → 14% | 14 → 18 | 3 | 4 → 5 | -0.175 | -0.774 |
| Jogador 4 | 2-6 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 14% → 18% | 18 → 22 | 3 | 5 → 5 | 0.014 | 0.862 |
| Jogador 4 | 2-7 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 22 → 29 | 0 | 5 → 5 | 0.115 | 0.000 |
| Jogador 4 | 3-1 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 29 → 36 | 0 | 5 → 5 | -0.159 | -0.878 |
| Jogador 4 | 3-2 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 36 → 45 | 0 | 5 → 5 | 0.050 | 0.905 |
| Jogador 4 | 3-3 | 2 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 45 → 55 | 0 | 5 → 5 | 0.000 | -1.341 |
| Jogador 4 | 3-4 | 3 | -2.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 55 → 63 | 2 | 5 → 5 | -0.005 | 0.000 |
| Jogador 4 | 3-5 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 63 → 76 | 0 | 5 → 5 | 0.000 | -0.846 |
| Jogador 4 | 3-6 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 76 → 91 | 0 | 5 → 5 | 0.020 | -0.908 |
| Jogador 4 | 3-7 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 91 → 104 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 4-1 | 3 | 4.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 104 → 118 | 0 | 5 → 6 | -0.019 | -0.942 |
| Jogador 4 | 4-2 | 3 | 4.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 118 → 128 | 2 | 6 → 6 | -0.071 | -0.921 |
| Jogador 4 | 4-3 | 3 | -2.000 | 8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 128 → 138 | 3 | 6 → 6 | 0.166 | -0.955 |
| Jogador 4 | 4-4 | 2 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 138 → 149 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 4-5 | 3 | -22.000 | -26.000 | 0 → 0 | 1 → 0 | 21% → 0% | 149 → 146 | 3 | 6 → 6 | 0.031 | -0.938 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 17, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 12 ações e piorou em 17.
- Jogador 4 — estado final: ouro 146, nível 6, vida 10.0, colocação 8.
| Jogador 5 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.228 | 0.000 |
| Jogador 5 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.188 | 0.000 |
| Jogador 5 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.013 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | -0.183 | 0.000 |
| Jogador 5 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 7 | 3 | 4 → 4 | 0.032 | -0.791 |
| Jogador 5 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | -0.003 | 0.862 |
| Jogador 5 | 2-3 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 14 | 1 | 4 → 4 | 0.009 | -0.810 |
| Jogador 5 | 2-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 20 | 0 | 4 → 4 | 0.233 | 0.000 |
| Jogador 5 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 20 → 28 | 0 | 4 → 5 | -0.026 | -0.827 |
| Jogador 5 | 2-6 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 1 | 14% → 18% | 28 → 34 | 2 | 5 → 5 | -0.030 | 0.862 |
| Jogador 5 | 2-7 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 34 → 41 | 1 | 5 → 5 | 0.051 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 41 → 52 | 0 | 5 → 5 | -0.164 | 0.937 |
| Jogador 5 | 3-2 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 0 | 18% → 18% | 52 → 60 | 2 | 5 → 5 | 0.018 | -0.846 |
| Jogador 5 | 3-3 | 2 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 60 → 72 | 0 | 5 → 5 | 0.000 | -1.363 |
| Jogador 5 | 3-4 | 3 | -2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 72 → 88 | 0 | 5 → 5 | 0.017 | 0.000 |
| Jogador 5 | 3-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 88 → 102 | 0 | 5 → 5 | 0.000 | -0.911 |
| Jogador 5 | 3-6 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 1 | 18% → 18% | 102 → 111 | 2 | 5 → 5 | 0.115 | 0.922 |
| Jogador 5 | 3-7 | 2 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 111 → 122 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 5 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 122 → 134 | 0 | 5 → 6 | 0.049 | 0.961 |
| Jogador 5 | 4-2 | 3 | 8.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 134 → 142 | 4 | 6 → 6 | 0.013 | 0.950 |
| Jogador 5 | 4-3 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 142 → 151 | 3 | 6 → 6 | -0.104 | 0.961 |
| Jogador 5 | 4-4 | 2 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 151 → 160 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 0 | 21% → 21% | 160 → 168 | 2 | 6 → 6 | -0.019 | -0.908 |
| Jogador 5 | 4-6 | 2 | 2.000 | -2.000 | 0 → 1 | 0 → 0 | 21% → 21% | 168 → 179 | 0 | 6 → 6 | 0.212 | 1.442 |
| Jogador 5 | 4-7 | 3 | -2.000 | 2.000 | 1 → 0 | 0 → 0 | 21% → 21% | 179 → 189 | 0 | 6 → 6 | 0.011 | 0.000 |
| Jogador 5 | 5-1 | 2 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 189 → 204 | 0 | 6 → 6 | 0.030 | -1.391 |
| Jogador 5 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 204 → 215 | 0 | 6 → 6 | 0.000 | -0.944 |
| Jogador 5 | 5-3 | 3 | -4.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 215 → 224 | 2 | 6 → 6 | -0.142 | 0.000 |
| Jogador 5 | 5-4 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 224 → 239 | 0 | 6 → 6 | 0.137 | 0.000 |
| Jogador 5 | 5-5 | 3 | -26.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 239 → 239 | 0 | 6 → 6 | -0.198 | -0.961 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11, IMMEDIATE_UPGRADE: 2, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 17.
- Jogador 5 — estado final: ouro 239, nível 6, vida 14.0, colocação 4.
| Jogador 6 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.025 | 0.000 |
| Jogador 6 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.143 | 0.000 |
| Jogador 6 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.014 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | 0.232 | 0.000 |
| Jogador 6 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 8 | 3 | 4 → 4 | -0.067 | 0.912 |
| Jogador 6 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 8 → 12 | 3 | 4 → 4 | -0.036 | 0.854 |
| Jogador 6 | 2-3 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 20 | 0 | 4 → 4 | -0.015 | 0.879 |
| Jogador 6 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 20 → 24 | 3 | 4 → 4 | 0.000 | 0.000 |
| Jogador 6 | 2-5 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 31 | 2 | 4 → 5 | 0.007 | 0.854 |
| Jogador 6 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 1 | 14% → 18% | 31 → 38 | 3 | 5 → 5 | -0.009 | 0.935 |
| Jogador 6 | 2-7 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 38 → 45 | 3 | 5 → 5 | 0.008 | 0.000 |
| Jogador 6 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 45 → 58 | 0 | 5 → 5 | 0.029 | 0.922 |
| Jogador 6 | 3-2 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 58 → 72 | 0 | 5 → 5 | -0.259 | 0.954 |
| Jogador 6 | 3-3 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 72 → 86 | 0 | 5 → 5 | 0.343 | 1.431 |
| Jogador 6 | 3-4 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 86 → 99 | 0 | 5 → 5 | -0.216 | 0.000 |
| Jogador 6 | 3-5 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 99 → 113 | 0 | 5 → 5 | 0.256 | 0.971 |
| Jogador 6 | 3-6 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 113 → 129 | 0 | 5 → 5 | -0.256 | 0.954 |
| Jogador 6 | 3-7 | 2 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 129 → 145 | 0 | 5 → 5 | 0.030 | 0.000 |
| Jogador 6 | 4-1 | 3 | 2.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 145 → 162 | 0 | 5 → 6 | 0.208 | 0.967 |
| Jogador 6 | 4-2 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 21% | 162 → 172 | 0 | 6 → 6 | -0.078 | -0.925 |
| Jogador 6 | 4-3 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 172 → 183 | 0 | 6 → 6 | 0.178 | 0.950 |
| Jogador 6 | 4-4 | 2 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 183 → 193 | 0 | 6 → 6 | -0.268 | 0.000 |
| Jogador 6 | 4-5 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 193 → 205 | 0 | 6 → 6 | 0.075 | 0.978 |
| Jogador 6 | 4-6 | 2 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 205 → 217 | 0 | 6 → 6 | -0.170 | 1.450 |
| Jogador 6 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 217 → 228 | 0 | 6 → 6 | 0.067 | 0.000 |
| Jogador 6 | 5-1 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 228 → 240 | 0 | 6 → 6 | -0.005 | 1.528 |
| Jogador 6 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 240 → 253 | 0 | 6 → 6 | -0.067 | 0.995 |
| Jogador 6 | 5-3 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 253 → 263 | 0 | 6 → 6 | 0.123 | -0.961 |
| Jogador 6 | 5-4 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 263 → 275 | 0 | 6 → 6 | 0.137 | 0.000 |
| Jogador 6 | 5-5 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 275 → 283 | 3 | 6 → 6 | -0.123 | 0.995 |
| Jogador 6 | 5-6 | 4 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 283 → 295 | 0 | 6 → 6 | 0.103 | 0.000 |
| Jogador 6 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 295 → 305 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 305 → 315 | 0 | 6 → 6 | 0.002 | 0.000 |
| Jogador 6 | 6-2 | 4 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 315 → 322 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 322 → 332 | 3 | 6 → 6 | -0.009 | -0.712 |
| Jogador 6 | 6-4 | 4 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 332 → 345 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 6-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 345 → 356 | 0 | 6 → 7 | -0.001 | -0.712 |
| Jogador 6 | 6-6 | 3 | 10.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 25% | 356 → 362 | 5 | 7 → 7 | 0.003 | -0.967 |
| Jogador 6 | 6-7 | 3 | -4.000 | 10.000 | 0 → 0 | 1 → 1 | 25% → 25% | 362 → 370 | 3 | 7 → 7 | 0.008 | 0.000 |
| Jogador 6 | 7-1 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 25% → 25% | 370 → 381 | 0 | 7 → 7 | -0.006 | -0.725 |
| Jogador 6 | 7-2 | 4 | -40.000 | -6.000 | 0 → 0 | 1 → 0 | 25% → 0% | 381 → 381 | 0 | 7 → 7 | -0.085 | -0.688 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 13, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 29 ações e piorou em 30.
- Jogador 6 — estado final: ouro 381, nível 7, vida 5.0, colocação 2.
| Jogador 7 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.155 | 0.000 |
| Jogador 7 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.013 | 0.000 |
| Jogador 7 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.011 | 0.000 |
| Jogador 7 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 7 | 1 | 3 → 4 | 0.016 | 0.000 |
| Jogador 7 | 2-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 10 | 2 | 4 → 4 | -0.021 | -0.791 |
| Jogador 7 | 2-2 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 12 | 4 | 4 → 4 | 0.000 | -0.810 |
| Jogador 7 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 15 | 3 | 4 → 4 | 0.016 | -0.827 |
| Jogador 7 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 19 | 3 | 4 → 4 | 0.000 | 0.000 |
| Jogador 7 | 2-5 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 24 | 2 | 4 → 5 | 0.009 | 0.821 |
| Jogador 7 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 24 → 28 | 3 | 5 → 5 | 0.015 | -0.810 |
| Jogador 7 | 2-7 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 28 → 35 | 0 | 5 → 5 | 0.059 | 0.000 |
| Jogador 7 | 3-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 35 → 44 | 0 | 5 → 5 | -0.131 | 0.937 |
| Jogador 7 | 3-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 44 → 53 | 0 | 5 → 5 | 0.069 | -0.894 |
| Jogador 7 | 3-3 | 2 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 53 → 65 | 0 | 5 → 5 | 0.000 | -1.316 |
| Jogador 7 | 3-4 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 65 → 77 | 0 | 5 → 5 | -0.049 | 0.000 |
| Jogador 7 | 3-5 | 3 | 4.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 77 → 90 | 0 | 5 → 5 | 0.114 | -0.878 |
| Jogador 7 | 3-6 | 3 | 2.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 90 → 102 | 0 | 5 → 5 | -0.001 | -0.894 |
| Jogador 7 | 3-7 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 102 → 115 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 115 → 129 | 0 | 5 → 6 | 0.005 | 1.000 |
| Jogador 7 | 4-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 129 → 139 | 2 | 6 → 6 | 0.044 | 0.983 |
| Jogador 7 | 4-3 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 139 → 147 | 4 | 6 → 6 | -0.032 | 0.995 |
| Jogador 7 | 4-4 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 147 → 156 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 156 → 168 | 0 | 6 → 6 | 0.010 | 0.967 |
| Jogador 7 | 4-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 168 → 179 | 0 | 6 → 6 | -0.014 | 0.000 |
| Jogador 7 | 4-7 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 179 → 192 | 0 | 6 → 6 | 0.041 | 0.000 |
| Jogador 7 | 5-1 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 192 → 207 | 0 | 6 → 6 | -0.055 | 1.468 |
| Jogador 7 | 5-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 207 → 218 | 3 | 6 → 6 | -0.031 | 1.018 |
| Jogador 7 | 5-3 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 218 → 235 | 0 | 6 → 6 | 0.000 | 1.012 |
| Jogador 7 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 235 → 248 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 248 → 262 | 0 | 6 → 6 | 0.000 | 1.012 |
| Jogador 7 | 5-6 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 262 → 273 | 3 | 6 → 6 | 0.002 | 0.740 |
| Jogador 7 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 273 → 286 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-1 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 286 → 303 | 0 | 6 → 6 | 0.000 | 1.002 |
| Jogador 7 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 303 → 317 | 3 | 6 → 6 | 0.000 | 0.768 |
| Jogador 7 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 317 → 331 | 0 | 6 → 6 | 0.000 | 0.755 |
| Jogador 7 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 331 → 344 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 344 → 358 | 0 | 6 → 7 | 0.000 | 0.755 |
| Jogador 7 | 6-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 358 → 369 | 3 | 7 → 7 | -0.046 | 1.024 |
| Jogador 7 | 6-7 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 369 → 379 | 3 | 7 → 7 | 0.128 | 0.000 |
| Jogador 7 | 7-1 | 4 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 379 → 389 | 4 | 7 → 7 | 0.002 | 0.781 |
| Jogador 7 | 7-2 | 4 | -2.000 | 10.000 | 0 → 0 | 0 → 0 | 25% → 25% | 389 → 386 | 4 | 7 → 7 | -0.002 | 0.741 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21; mudanças de composição: 0; posicionamento melhorou em 21 ações e piorou em 16.
- Jogador 7 — estado final: ouro 386, nível 7, vida 37.0, colocação 1.
| Jogador 8 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 8 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.114 | 0.000 |
| Jogador 8 | 1-3 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 5 | 1 | 3 → 3 | 0.008 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | 0.226 | 0.000 |
| Jogador 8 | 2-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 12 | 2 | 4 → 4 | -0.109 | 0.837 |
| Jogador 8 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 18 | 0 | 4 → 4 | 0.137 | -0.810 |
| Jogador 8 | 2-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 22 | 3 | 4 → 4 | -0.210 | 0.837 |
| Jogador 8 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 22 → 25 | 3 | 4 → 4 | -0.030 | 0.000 |
| Jogador 8 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 25 → 32 | 0 | 4 → 5 | 0.210 | -0.827 |
| Jogador 8 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 32 → 37 | 3 | 5 → 5 | 0.010 | -0.879 |
| Jogador 8 | 2-7 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 37 → 43 | 3 | 5 → 5 | 0.056 | 0.000 |
| Jogador 8 | 3-1 | 3 | -2.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 48 | 4 | 5 → 5 | 0.013 | -0.878 |
| Jogador 8 | 3-2 | 3 | -2.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 48 → 54 | 4 | 5 → 5 | -0.244 | -0.925 |
| Jogador 8 | 3-3 | 2 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 66 | 0 | 5 → 5 | 0.000 | 1.406 |
| Jogador 8 | 3-4 | 3 | 4.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 66 → 79 | 0 | 5 → 5 | 0.122 | 0.000 |
| Jogador 8 | 3-5 | 3 | 2.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 79 → 90 | 0 | 5 → 5 | 0.142 | -0.878 |
| Jogador 8 | 3-6 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 90 → 103 | 0 | 5 → 5 | 0.013 | 0.967 |
| Jogador 8 | 3-7 | 2 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 103 → 116 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 116 → 130 | 0 | 5 → 6 | 0.005 | -0.905 |
| Jogador 8 | 4-2 | 3 | 8.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 130 → 137 | 4 | 6 → 6 | 0.032 | 0.933 |
| Jogador 8 | 4-3 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 137 → 144 | 3 | 6 → 6 | -0.001 | -0.938 |
| Jogador 8 | 4-4 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 144 → 152 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 4-5 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 152 → 161 | 2 | 6 → 6 | -0.141 | -0.921 |
| Jogador 8 | 4-6 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 161 → 174 | 0 | 6 → 6 | 0.000 | -1.357 |
| Jogador 8 | 4-7 | 3 | 4.000 | -10.000 | 0 → 0 | 0 → 0 | 21% → 21% | 174 → 188 | 0 | 6 → 6 | 0.143 | 0.000 |
| Jogador 8 | 5-1 | 2 | -32.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 0% | 188 → 190 | 0 | 6 → 6 | -0.305 | -1.391 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14; mudanças de composição: 0; posicionamento melhorou em 16 ações e piorou em 14.
- Jogador 8 — estado final: ouro 190, nível 6, vida 2.0, colocação 7.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 21 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 17 | 12 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 20 | 11 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 18 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 15 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 14 | 7 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 21 | 12 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 14 | 9 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **4**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 21 | 0 | 13 | 0 | 50 | 0 |
- Jogador 1 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 9): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (5, step 11): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (5, step 12): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (6, step 14): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (6, step 15): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (7, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (7, step 18): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (8, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (9, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (10, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (11, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (12, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (13, step 34): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (13, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (14, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (15, step 39): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (15, step 40): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (16, step 43): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (19, step 51): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (20, step 53): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (21, step 56): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (21, step 57): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (22, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (23, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (24, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (25, step 66): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (25, step 67): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (26, step 69): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (27, step 71): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (27, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 17 | 0 | 12 | 0 | 75 | 0 |
- Jogador 2 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (4, step 8): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (5, step 11): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (5, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (6, step 14): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (6, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (7, step 17): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (7, step 18): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (8, step 20): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (9, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (10, step 25): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (11, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (12, step 31): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (13, step 34): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (13, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (14, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (15, step 39): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (16, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (17, step 46): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (19, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (20, step 53): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (21, step 56): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (21, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (22, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (23, step 61): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (23, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (24, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (25, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (25, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (26, step 69): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (27, step 71): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (27, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (28, step 74): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (29, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (29, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (30, step 80): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (31, step 83): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (31, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (31, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (32, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 20 | 0 | 11 | 0 | 49 | 0 |
- Jogador 3 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 8): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (5, step 11): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (5, step 12): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 14): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (6, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 17): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 18): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (8, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (9, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (10, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (11, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (12, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (15, step 39): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (16, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (17, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (19, step 51): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 53): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 59): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (23, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (24, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (25, step 66): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (25, step 67): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (26, step 69): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (27, step 71): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (27, step 72): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (28, step 74): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 18 | 0 | 7 | 0 | 51 | 0 |
- Jogador 4 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 8): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 9): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (5, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (5, step 12): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (6, step 14): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (6, step 15): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 18): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (8, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (9, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (10, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (10, step 26): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (11, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (12, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (13, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (13, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (14, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (15, step 39): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (16, step 43): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (17, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (19, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (20, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (21, step 56): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (21, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (22, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (23, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (23, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 15 | 0 | 6 | 0 | 64 | 0 |
- Jogador 5 — BUY (2, step 2): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (4, step 8): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (5, step 11): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (5, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (6, step 14): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (6, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (7, step 17): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (7, step 18): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (10, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (11, step 28): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (12, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (13, step 34): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (13, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (14, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (15, step 39): ouro gasto realizado=0.0, ouro recuperado=5.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (17, step 45): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (17, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (20, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (21, step 56): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (21, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (22, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (23, step 61): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (23, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (24, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (25, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (25, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (26, step 69): ouro gasto realizado=0.0, ouro recuperado=5.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (28, step 74): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (28, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (29, step 77): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 14 | 0 | 7 | 0 | 107 | 0 |
- Jogador 6 — BUY (2, step 2): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (4, step 8): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (5, step 11): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (5, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (6, step 14): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (6, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (7, step 18): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (8, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (9, step 22): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (10, step 25): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (11, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (12, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (13, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (13, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (14, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (15, step 39): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (16, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (16, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (17, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (19, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (20, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (21, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (21, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (22, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (23, step 61): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (23, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (24, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (25, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (25, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (26, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (27, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (27, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (28, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (28, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (29, step 77): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (30, step 80): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (30, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (31, step 83): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (34, step 95): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (35, step 97): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (35, step 98): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (35, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (36, step 101): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (38, step 109): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (38, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (39, step 112): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (39, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (40, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (40, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (41, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (41, step 120): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (41, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 21 | 0 | 12 | 0 | 86 | 0 |
- Jogador 7 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (4, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (5, step 11): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (5, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (6, step 14): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (6, step 15): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (7, step 17): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (7, step 18): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (8, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (9, step 22): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (10, step 25): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (11, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (12, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (13, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (13, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (14, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (15, step 39): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (16, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (17, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (20, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (21, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (21, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (22, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (23, step 61): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (23, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (24, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (25, step 66): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (25, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (26, step 69): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (27, step 71): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (27, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (28, step 74): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (31, step 84): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (31, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (32, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (32, step 88): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (33, step 91): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (34, step 94): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (34, step 95): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (38, step 109): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (38, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (39, step 112): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (39, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (40, step 115): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (40, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (41, step 119): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 120): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 14 | 0 | 9 | 0 | 59 | 0 |
- Jogador 8 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (3, step 5): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (4, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (5, step 11): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (5, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (6, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (7, step 17): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (7, step 18): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (8, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (9, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (10, step 25): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (10, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (11, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (11, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (12, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (12, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (13, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (13, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (14, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (15, step 39): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (15, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (16, step 42): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (16, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (17, step 45): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (17, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (18, step 48): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (19, step 50): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (20, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (20, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (21, step 56): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (21, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (22, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (23, step 61): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (23, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (24, step 64): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (25, step 66): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (25, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (26, step 69): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 44 | 6 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 5 | 0 |
- **Jogador 1 · round 10** — ações: MOVE=2.
- **Jogador 1 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 12** — ações: MOVE=2.
- **Jogador 1 · round 13** — ações: BUY=1, SELL=1.
- **Jogador 1 · round 14** — ações: SELL=1.
- **Jogador 1 · round 15** — ações: SELL=2.
- **Jogador 1 · round 16** — ações: SELL=2.
- **Jogador 1 · round 17** — ações: SELL=1.
- **Jogador 1 · round 18** — ações: SELL=1.
- **Jogador 1 · round 19** — ações: SELL=2.
- **Jogador 1 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 21** — ações: BUY=2.
- **Jogador 1 · round 22** — ações: BUY=1.
- **Jogador 1 · round 23** — ações: BUY=1.
- **Jogador 1 · round 24** — ações: BUY=1.
- **Jogador 1 · round 25** — ações: BUY=1, SELL=1.
- **Jogador 1 · round 26** — ações: SELL=1.
- **Jogador 1 · round 27** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 4** — ações: BUY=2.
- **Jogador 1 · round 5** — ações: BUY=2.
- **Jogador 1 · round 6** — ações: BUY=2.
- **Jogador 1 · round 7** — ações: BUY=2.
- **Jogador 1 · round 8** — ações: BUY=1.
- **Jogador 1 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 3 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 15 BUY, step 42 SELL, step 59 BUY. DA_18_Warwick: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 2 | 54 | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 |
- **Jogador 2 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 14** — ações: SELL=1.
- **Jogador 2 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 17** — ações: SELL=2.
- **Jogador 2 · round 18** — ações: SELL=1.
- **Jogador 2 · round 19** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 22** — ações: BUY=1.
- **Jogador 2 · round 23** — ações: MOVE=2.
- **Jogador 2 · round 24** — ações: MOVE=1.
- **Jogador 2 · round 25** — ações: MOVE=2.
- **Jogador 2 · round 26** — ações: SELL=1.
- **Jogador 2 · round 27** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 28** — ações: SELL=1.
- **Jogador 2 · round 29** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 30** — ações: SELL=1.
- **Jogador 2 · round 31** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 32** — ações: SELL=1.
- **Jogador 2 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 8** — ações: BUY=1.
- **Jogador 2 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 9 MOVE, step 12 MOVE, step 15 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 15 MOVE, step 18 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 15 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 23 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 18 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 18 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 35 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 61 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 54 MOVE, step 62 MOVE, step 64 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 61 MOVE, step 64 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 61 MOVE, step 62 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 64 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 66 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 64 MOVE, step 67 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 64 MOVE, step 66 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 66 MOVE, step 67 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 67 MOVE, step 72 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 84 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 3 | 45 | 7 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 5 | 0 |
- **Jogador 3 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 13** — ações: HOLD=2.
- **Jogador 3 · round 14** — ações: HOLD=1.
- **Jogador 3 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 17** — ações: SELL=2.
- **Jogador 3 · round 18** — ações: SELL=1.
- **Jogador 3 · round 19** — ações: SELL=2.
- **Jogador 3 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 21** — ações: BUY=1.
- **Jogador 3 · round 22** — ações: BUY=1.
- **Jogador 3 · round 23** — ações: BUY=1.
- **Jogador 3 · round 24** — ações: BUY=1.
- **Jogador 3 · round 25** — ações: BUY=1, SELL=1.
- **Jogador 3 · round 26** — ações: BUY=1.
- **Jogador 3 · round 27** — ações: SELL=2.
- **Jogador 3 · round 28** — ações: SELL=1.
- **Jogador 3 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 5** — ações: BUY=2.
- **Jogador 3 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 7** — ações: BUY=2.
- **Jogador 3 · round 8** — ações: BUY=1.
- **Jogador 3 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 23 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 40 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 22 BUY, step 51 SELL, step 53 BUY. DA_18_Tristana: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 3 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 20 BUY, step 50 SELL, step 64 BUY. DA_18_Rengar: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
| Jogador 4 | 40 | 17 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 16 | 0 |
- **Jogador 4 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 11** — ações: MOVE=2.
- **Jogador 4 · round 12** — ações: MOVE=2.
- **Jogador 4 · round 13** — ações: MOVE=2.
- **Jogador 4 · round 14** — ações: SELL=1.
- **Jogador 4 · round 15** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 16** — ações: SELL=2.
- **Jogador 4 · round 17** — ações: SELL=2.
- **Jogador 4 · round 18** — ações: SELL=1.
- **Jogador 4 · round 19** — ações: MOVE=1, SELL=1.
- **Jogador 4 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 22** — ações: BUY=1.
- **Jogador 4 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 4** — ações: BUY=2.
- **Jogador 4 · round 5** — ações: BUY=2.
- **Jogador 4 · round 6** — ações: BUY=2.
- **Jogador 4 · round 7** — ações: BUY=2.
- **Jogador 4 · round 8** — ações: BUY=1.
- **Jogador 4 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 3 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 28 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 28 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 28 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 28 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 31 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 51 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 40 MOVE, step 51 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 39 BUY, step 45 SELL, step 53 BUY. DA_18_Yunara: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 40 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 51 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 57 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 51 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 5 | 44 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 |
- **Jogador 5 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 12** — ações: MOVE=2.
- **Jogador 5 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 14** — ações: SELL=1.
- **Jogador 5 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 5 · round 16** — ações: SELL=1.
- **Jogador 5 · round 17** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 18** — ações: SELL=1.
- **Jogador 5 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 22** — ações: BUY=1.
- **Jogador 5 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 24** — ações: MOVE=1.
- **Jogador 5 · round 25** — ações: MOVE=2.
- **Jogador 5 · round 26** — ações: SELL=1.
- **Jogador 5 · round 28** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 29** — ações: SELL=1.
- **Jogador 5 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 8** — ações: MOVE=1.
- **Jogador 5 · round 9** — ações: MOVE=2.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 9 MOVE, step 12 MOVE, step 15 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 15 MOVE, step 18 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 15 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 20 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 18 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 6 MOVE, step 22 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 23 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 22 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 18 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 64 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 54 MOVE, step 66 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 66 MOVE, step 67 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 6 | 68 | 62 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 61 | 0 |
- **Jogador 6 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 12** — ações: MOVE=2.
- **Jogador 6 · round 13** — ações: MOVE=2.
- **Jogador 6 · round 14** — ações: MOVE=1.
- **Jogador 6 · round 15** — ações: MOVE=2.
- **Jogador 6 · round 16** — ações: MOVE=2.
- **Jogador 6 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 6 · round 18** — ações: SELL=1.
- **Jogador 6 · round 19** — ações: MOVE=1, SELL=1.
- **Jogador 6 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 20** — ações: MOVE=2.
- **Jogador 6 · round 21** — ações: MOVE=2.
- **Jogador 6 · round 22** — ações: MOVE=1.
- **Jogador 6 · round 23** — ações: MOVE=2.
- **Jogador 6 · round 24** — ações: MOVE=1.
- **Jogador 6 · round 25** — ações: MOVE=2.
- **Jogador 6 · round 26** — ações: MOVE=1.
- **Jogador 6 · round 27** — ações: MOVE=2.
- **Jogador 6 · round 28** — ações: MOVE=2.
- **Jogador 6 · round 29** — ações: SELL=1.
- **Jogador 6 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 30** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 31** — ações: SELL=1.
- **Jogador 6 · round 34** — ações: BUY=1.
- **Jogador 6 · round 35** — ações: BUY=1, MOVE=1, SELL=1.
- **Jogador 6 · round 36** — ações: SELL=1.
- **Jogador 6 · round 37** — ações: HOLD=2.
- **Jogador 6 · round 38** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 39** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 40** — ações: MOVE=2.
- **Jogador 6 · round 41** — ações: MOVE=3.
- **Jogador 6 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 7** — ações: MOVE=2.
- **Jogador 6 · round 8** — ações: BUY=1.
- **Jogador 6 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 9 MOVE, step 12 MOVE, step 15 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 15 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 6 MOVE, step 17 MOVE, step 18 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 15 MOVE, step 18 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 18 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 18 MOVE, step 23 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 17 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 31 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 39 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 39 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 40 MOVE, step 42 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 39 MOVE, step 42 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 39 MOVE, step 42 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 43 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 42 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 39 MOVE, step 40 MOVE, step 51 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 42 MOVE, step 46 MOVE, step 51 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 46 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 51 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 53 MOVE, step 54 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 51 MOVE, step 53 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 53 MOVE, step 54 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 53 MOVE, step 56 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 54 MOVE, step 57 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 57 MOVE, step 61 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 59 MOVE, step 61 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 59 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 61 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 62 MOVE, step 64 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 51 MOVE, step 64 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 61 MOVE, step 62 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 51 MOVE, step 64 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 66 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 61 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 64 MOVE, step 66 MOVE, step 69 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 61 MOVE, step 67 MOVE, step 69 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 66 MOVE, step 67 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 66 MOVE, step 69 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 67 MOVE, step 71 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 67 MOVE, step 69 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 64 MOVE, step 74 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 69 MOVE, step 72 MOVE, step 74 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 72 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 64 MOVE, step 74 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 74 MOVE, step 75 MOVE, step 81 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 95 BUY, step 97 SELL, step 98 BUY. DA_18_KhaZix: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 110 MOVE, step 113 MOVE, step 116 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 113 MOVE, step 117 MOVE, step 119 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 113 MOVE, step 116 MOVE, step 119 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 116 MOVE, step 117 MOVE, step 120 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 116 MOVE, step 119 MOVE, step 120 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 120 MOVE, step 121 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 69 MOVE, step 71 MOVE, step 121 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 7 | 71 | 24 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 22 | 0 |
- **Jogador 7 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 11** — ações: MOVE=2.
- **Jogador 7 · round 12** — ações: MOVE=2.
- **Jogador 7 · round 13** — ações: MOVE=2.
- **Jogador 7 · round 14** — ações: SELL=1.
- **Jogador 7 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 18** — ações: SELL=1.
- **Jogador 7 · round 19** — ações: SELL=1.
- **Jogador 7 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 22** — ações: BUY=1.
- **Jogador 7 · round 23** — ações: MOVE=2.
- **Jogador 7 · round 24** — ações: MOVE=1.
- **Jogador 7 · round 25** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 26** — ações: SELL=1.
- **Jogador 7 · round 27** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 28** — ações: SELL=1.
- **Jogador 7 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 31** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 32** — ações: BUY=1, SELL=1.
- **Jogador 7 · round 33** — ações: SELL=1.
- **Jogador 7 · round 34** — ações: BUY=1, SELL=1.
- **Jogador 7 · round 35** — ações: HOLD=3.
- **Jogador 7 · round 36** — ações: HOLD=3.
- **Jogador 7 · round 37** — ações: HOLD=3.
- **Jogador 7 · round 38** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 39** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 40** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 41** — ações: BUY=1, MOVE=2.
- **Jogador 7 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 6** — ações: BUY=2.
- **Jogador 7 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 8** — ações: BUY=1.
- **Jogador 7 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 18 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 18 MOVE, step 28 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 18 MOVE, step 23 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 28 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 28 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 28 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 31 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 6 MOVE, step 35 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 40 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 40 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 22 BUY, step 42 SELL, step 53 BUY. DA_18_Sejuani: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 61 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 54 MOVE, step 62 MOVE, step 64 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 64 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 57 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 67 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 94 BUY, step 95 SELL, step 109 BUY. DA_CrimsonRaptor18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 117 MOVE, step 120 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 113 MOVE, step 120 MOVE, step 121 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 8 | 43 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 |
- **Jogador 8 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 14** — ações: SELL=1.
- **Jogador 8 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 18** — ações: SELL=1.
- **Jogador 8 · round 19** — ações: SELL=1.
- **Jogador 8 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 22** — ações: BUY=1.
- **Jogador 8 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 24** — ações: SELL=1.
- **Jogador 8 · round 25** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 26** — ações: SELL=1.
- **Jogador 8 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 6** — ações: MOVE=2.
- **Jogador 8 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 8** — ações: BUY=1.
- **Jogador 8 · round 9** — ações: MOVE=2.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 9 MOVE, step 12 MOVE, step 14 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 14 MOVE, step 15 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 12 MOVE, step 14 MOVE, step 18 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 18 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 18 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 6 MOVE, step 22 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 23 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 15 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 15 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 35 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 57 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| LOW | Jogador 1 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-1 | 213 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-2 | 261 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-3 | 310 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-4 | 347 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-5 | 396 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-6 | 444 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-7 | 492 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 540 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-2 | 589 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-3 | 626 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-5 | 723 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-6 | 773 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 809 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-1 | 858 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 907 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 908 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-3 | 957 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-3 | 958 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-4 | 994 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-4 | 995 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-5 | 1044 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-5 | 1045 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-6 | 1083 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-6 | 1084 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-7 | 1134 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-7 | 1135 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-1 | 1172 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-1 | 1173 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-2 | 1225 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-2 | 1226 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 2 | 3-3 | 37 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yorick) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 2 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-4 | 166 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-1 | 214 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-2 | 262 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-2 | 263 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-3 | 311 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-3 | 312 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-4 | 349 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-4 | 350 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-5 | 398 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-5 | 399 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-6 | 447 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-6 | 448 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-7 | 496 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 497 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-1 | 545 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-1 | 546 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-2 | 596 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-3 | 634 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-4 | 683 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-5 | 731 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-6 | 779 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-7 | 815 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-1 | 863 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-1 | 864 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-2 | 912 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-2 | 913 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-3 | 962 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-3 | 963 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-4 | 1000 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-4 | 1001 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1049 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1085 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-6 | 1086 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1134 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-7 | 1135 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1172 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-1 | 1173 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1221 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-2 | 1222 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1272 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-3 | 1273 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-4 | 1323 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-4 | 1324 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-5 | 1375 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-5 | 1376 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-6 | 1440 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-6 | 1441 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-7 | 1490 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-7 | 1491 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-1 | 1542 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-1 | 1543 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-2 | 1608 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 6-2 | 1609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 3 | 4-7 | 67 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Elise) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 3 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 2-1 | 214 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 3-1 | 540 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 576 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 611 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 659 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 3-4 | 660 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 709 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 3-5 | 710 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 759 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 3-6 | 760 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 796 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 3-7 | 797 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 845 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-1 | 846 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 894 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-2 | 895 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 944 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-3 | 945 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 981 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-4 | 982 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1031 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-5 | 1032 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1069 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-6 | 1070 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1121 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 4-7 | 1122 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1160 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 5-1 | 1161 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 5-2 | 1212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1263 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-3 | 1264 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 5-4 | 1301 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-4 | 1302 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-5 | 398 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-6 | 446 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-1 | 542 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-2 | 590 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-3 | 628 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-5 | 1041 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-5 | 1042 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-1 | 213 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-1 | 214 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-2 | 262 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-2 | 263 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-3 | 312 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-1 | 540 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-2 | 588 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-3 | 625 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-4 | 673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-5 | 722 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-2 | 911 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 962 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-3 | 963 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-4 | 1000 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-4 | 1001 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-5 | 1052 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-5 | 1053 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-6 | 1092 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-7 | 1143 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-1 | 1182 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-2 | 1232 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-3 | 1283 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-3 | 1284 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-4 | 1336 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-4 | 1337 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-5 | 1389 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-5 | 1390 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 6 | 6-3 | 97 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_KhaZix) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 6 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 309 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 310 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 2-4 | 346 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-4 | 347 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 2-5 | 395 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-5 | 396 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 2-6 | 445 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-6 | 446 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 2-7 | 494 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 495 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-2 | 591 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 627 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 628 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-4 | 676 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 772 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 808 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 856 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 857 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-2 | 905 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-2 | 906 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-3 | 954 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-4 | 990 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-4 | 991 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-5 | 1039 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1040 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1076 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1077 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-2 | 1209 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-2 | 1210 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-3 | 1258 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-3 | 1259 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-4 | 1308 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-4 | 1309 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-5 | 1359 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-5 | 1360 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-6 | 1424 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-6 | 1425 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-7 | 1475 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-7 | 1476 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-1 | 1527 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 6-1 | 1528 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-2 | 1591 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 6-2 | 1592 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-3 | 1657 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-4 | 1724 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-5 | 1776 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-6 | 1829 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-7 | 1881 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 7-1 | 1949 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 7-2 | 2020 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 7-2 | 2021 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 7 | 6-1 | 91 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Azir) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 6-2 | 95 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 7 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 1-3 | 118 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-4 | 166 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 1-4 | 167 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-1 | 215 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-1 | 216 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-2 | 265 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-2 | 266 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-3 | 314 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-3 | 315 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-4 | 352 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-4 | 353 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-5 | 401 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-5 | 402 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-6 | 450 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-6 | 451 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-7 | 499 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 500 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-1 | 548 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-1 | 549 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-2 | 597 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 598 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-3 | 635 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 636 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-4 | 685 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 686 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-5 | 734 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 735 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-6 | 783 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 784 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-7 | 820 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 821 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-1 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 871 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-2 | 919 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 920 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-3 | 968 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-4 | 1005 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1006 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-5 | 1054 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1055 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-6 | 1091 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1092 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-7 | 1140 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-1 | 1177 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1178 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-2 | 1226 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1227 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-3 | 1276 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1277 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-4 | 1327 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-4 | 1328 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-5 | 1379 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-5 | 1380 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-6 | 1442 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-6 | 1443 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-7 | 1493 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-7 | 1494 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-1 | 1547 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-1 | 1548 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-2 | 1611 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-2 | 1612 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-3 | 1651 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-3 | 1652 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-4 | 1691 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-4 | 1692 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-5 | 1731 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-5 | 1732 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-6 | 1782 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 6-6 | 1783 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-7 | 1833 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-1 | 1896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-2 | 1963 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| MEDIUM | Jogador 8 | 4-6 | 64 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 8 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-3 | 309 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-4 | 345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 4-5 | 1036 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 4-6 | 1072 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 5-1 | 1161 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-1 | 1162 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- A geometria nativa 4x7 row-major, combinada às regras de PositioningEngine, BoardEvaluation e NativeSpatialContext, estabelece as linhas 0-1 como frontline; o Viewer só aplica essa convenção após validar o contrato geométrico do snapshot.
- Alertas role/linha com orientação comprovada são revisões estruturais de baixa severidade, não erros táticos: alcance, ameaças e proteção contextual ainda precisam de evidência.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
