<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3857**
- Achados: **285**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 8 | LOW: 277

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **439**
- Avisos dentro do trecho de ações ativas auditado: **0**
- Avisos fora do limite de ações ativas: **439**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

### Geometria e proteção de posicionamento

| Jogador | Snapshots | Orientação validada | Orientação inconclusiva | Revisões estruturais | Proteção de carry | Ameaçados | Sem ameaça no mapa | Ameaça inconclusiva |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 71 | 71 | 0 | 0 | 0 | 0 | 0 | 313 |
| Jogador 2 | 125 | 125 | 0 | 0 | 0 | 0 | 0 | 645 |
| Jogador 3 | 79 | 79 | 0 | 0 | 0 | 0 | 0 | 360 |
| Jogador 4 | 79 | 79 | 0 | 0 | 0 | 0 | 0 | 359 |
| Jogador 5 | 62 | 62 | 0 | 0 | 0 | 0 | 0 | 259 |
| Jogador 6 | 133 | 133 | 0 | 0 | 0 | 0 | 0 | 700 |
| Jogador 7 | 134 | 134 | 0 | 0 | 0 | 0 | 0 | 708 |
| Jogador 8 | 88 | 88 | 0 | 0 | 0 | 0 | 0 | 414 |

As revisões de carry usam apenas vizinhança local de unidades aliadas. Sem alcance e ameaças inimigas no snapshot, a conclusão tática permanece inconclusiva.

## Metadados da sessão

- Match ID: ff1b8d0f-ccd6-4004-99fd-ca8ef5538d4b
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: 577976d22ec12633b564279b9cf74e3b9198663adef65f85d41509ad8979a005
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v9 v9 | numeric ['agent', 7960] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3559 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2829**
- Entradas posteriores à eliminação ignoradas: **1028**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 191 | 6 | 0 | 0 | 23 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 416 | 7 | 0 | 0 | 21 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 360 | 7 | 0 | 12 | 22 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 48 | 16 | 9 | 0 | 0 | 1 | 20 | 0.0002 | 0 | 0/50 |
- Jogador 1 — ações por estratégia: None::BUY: 16, None::ITEM: 2, None::MOVE_BENCH: 20, None::PASS: 1, None::SELL: 9
- Jogador 1 — warnings de posicionamento: ativos=0, fora da janela=14, repetidos=0, não processados pelo limite=36 (outside_active_action_window: 14).
- Jogador 1 — recompensas por ação: BUY: média -0.0013 (n=16), ITEM: média 0.0000 (n=2), MOVE_BENCH: média 0.0015 (n=20), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=9)
| Jogador 2 | 84 | 21 | 13 | 0 | 0 | 6 | 35 | 0.0008 | 0 | 0/67 |
- Jogador 2 — ações por estratégia: None::BUY: 21, None::ITEM: 9, None::MOVE_BENCH: 35, None::PASS: 6, None::SELL: 13
- Jogador 2 — warnings de posicionamento: ativos=0, fora da janela=67, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 67).
- Jogador 2 — recompensas por ação: BUY: média -0.0005 (n=21), ITEM: média 0.0033 (n=9), MOVE_BENCH: média 0.0017 (n=35), PASS: média -0.0017 (n=6), SELL: média 0.0000 (n=13)
| Jogador 3 | 53 | 21 | 12 | 0 | 0 | 1 | 19 | 0.0002 | 0 | 0/51 |
- Jogador 3 — ações por estratégia: None::BUY: 21, None::MOVE_BENCH: 19, None::PASS: 1, None::SELL: 12
- Jogador 3 — warnings de posicionamento: ativos=0, fora da janela=21, repetidos=0, não processados pelo limite=30 (outside_active_action_window: 21).
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=21), MOVE_BENCH: média 0.0005 (n=19), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=12)
| Jogador 4 | 53 | 23 | 12 | 0 | 0 | 1 | 16 | 0.0002 | 0 | 0/46 |
- Jogador 4 — ações por estratégia: None::BUY: 23, None::ITEM: 1, None::MOVE_BENCH: 16, None::PASS: 1, None::SELL: 12
- Jogador 4 — warnings de posicionamento: ativos=0, fora da janela=16, repetidos=0, não processados pelo limite=30 (outside_active_action_window: 16).
- Jogador 4 — recompensas por ação: BUY: média -0.0013 (n=23), ITEM: média 0.0000 (n=1), MOVE_BENCH: média 0.0025 (n=16), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=12)
| Jogador 5 | 42 | 11 | 3 | 0 | 0 | 1 | 27 | 0.0000 | 0 | 0/63 |
- Jogador 5 — ações por estratégia: None::BUY: 11, None::MOVE_BENCH: 27, None::PASS: 1, None::SELL: 3
- Jogador 5 — warnings de posicionamento: ativos=0, fora da janela=21, repetidos=0, não processados pelo limite=42 (outside_active_action_window: 21).
- Jogador 5 — recompensas por ação: BUY: média 0.0000 (n=11), MOVE_BENCH: média 0.0000 (n=27), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=3)
| Jogador 6 | 92 | 21 | 11 | 0 | 0 | 1 | 41 | 0.0003 | 0 | 0/42 |
- Jogador 6 — ações por estratégia: None::BUY: 21, None::ITEM: 14, None::MOVE_BENCH: 41, None::OTHER: 4, None::PASS: 1, None::SELL: 11
- Jogador 6 — warnings de posicionamento: ativos=0, fora da janela=42, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 42).
- Jogador 6 — recompensas por ação: BUY: média 0.0000 (n=21), ITEM: média 0.0000 (n=14), MOVE_BENCH: média 0.0017 (n=41), OTHER: média -0.0100 (n=4), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=11)
| Jogador 7 | 85 | 22 | 14 | 0 | 0 | 6 | 37 | 0.0005 | 0 | 0/78 |
- Jogador 7 — ações por estratégia: None::BUY: 22, None::ITEM: 6, None::MOVE_BENCH: 37, None::PASS: 6, None::SELL: 14
- Jogador 7 — warnings de posicionamento: ativos=0, fora da janela=78, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 78).
- Jogador 7 — recompensas por ação: BUY: média -0.0004 (n=22), ITEM: média 0.0000 (n=6), MOVE_BENCH: média 0.0022 (n=37), PASS: média -0.0050 (n=6), SELL: média 0.0000 (n=14)
| Jogador 8 | 59 | 23 | 15 | 0 | 0 | 1 | 20 | 0.0002 | 0 | 0/42 |
- Jogador 8 — ações por estratégia: None::BUY: 23, None::MOVE_BENCH: 20, None::PASS: 1, None::SELL: 15
- Jogador 8 — warnings de posicionamento: ativos=0, fora da janela=18, repetidos=0, não processados pelo limite=24 (outside_active_action_window: 18).
- Jogador 8 — recompensas por ação: BUY: média -0.0009 (n=23), MOVE_BENCH: média 0.0015 (n=20), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=15)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 07:46:00 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 1 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 07:46:09 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 07:46:13 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-2 | 07:46:22 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 07:46:25 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 07:46:34 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 07:46:38 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 1-4 | 07:46:47 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 07:46:50 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Xayah (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 07:46:59 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 2-1 | 07:47:03 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 07:47:11 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 07:47:15 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 14 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 2-3 | 07:47:23 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 18 | 1 | — | — | -0.0200 |  |
| Jogador 1 | 2-3 | 07:47:27 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 07:47:35 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 25 | 1 | — | — | -0.0100 |  |
| Jogador 1 | 2-4 | 07:47:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 07:47:47 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 1 | 2-5 | 07:47:52 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 07:48:02 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 37 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 07:48:06 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Rubrivirim (i:2.0) | None | — | 37 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 07:48:14 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 43 | 3 | — | — | -0.0100 |  |
| Jogador 1 | 2-7 | 07:48:19 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 07:48:27 | VENDEU: Xayah (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 07:48:31 | MOVE Bench -> Board: Ornn (i:2.0) <-> Kog'Maw (i:6.0) | None | — | 55 | 4 | — | — | 0.0100 |  |
| Jogador 1 | 3-2 | 07:48:40 | VENDEU: Caitlyn (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 07:48:44 | VENDEU: Kog'Maw (i:6.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 07:48:53 | VENDEU: Kog'Maw (i:6.0) | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 07:48:57 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Ornn (i:2.0) | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 07:49:05 | VENDEU: Ornn (i:2.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 07:49:10 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 07:49:18 | VENDEU: Yunara (i:4.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 07:49:22 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Master Yi (i:6.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 07:49:31 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 07:49:35 | MOVE Bench -> Board: Nidalee (i:8.0) <-> Master Yi (i:6.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 07:49:43 | VENDEU: Master Yi (i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 07:49:48 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Nidalee (i:8.0) (tabuleiro slot 7) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 07:49:56 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 07:50:00 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 07:50:10 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 07:50:14 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 07:50:23 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 07:50:26 | MOVE Bench -> Board: Teemo (i:4.0) <-> Nidalee (i:8.0) | None | — | 156 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-4 | 07:50:35 | VENDEU: Warwick (i:4.0) | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 07:50:39 | MOVE Bench -> Board: Nidalee (i:8.0) <-> Rubrivirim (i:2.0) | None | — | 168 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-5 | 07:50:47 | VENDEU: Rubrivirim (i:2.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 07:50:51 | MOVE Bench -> Board: Rengar (i:6.0) <-> Teemo (i:4.0) | None | — | 179 | 5 | — | — | 0.0100 |  |
| Jogador 2 | ? | 07:46:00 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 07:46:09 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 07:46:13 | MOVE Bench -> Board: Leona (i:2.0) <-> Veigar (i:2.0) | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 1-2 | 07:46:22 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 07:46:25 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 07:46:34 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 07:46:38 | MOVE Bench -> Board: Yunara (i:4.0) <-> Sejuani (i:4.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 1-4 | 07:46:47 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 07:46:50 | MOVE Bench -> Board: Vi (i:6.0) <-> Yunara (i:4.0) | None | — | 3 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 2-1 | 07:46:59 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 07:47:03 | MOVE Bench -> Board: Yunara (i:4.0) <-> Vi (i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-2 | 07:47:11 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 07:47:15 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-3 | 07:47:23 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 07:47:27 | MOVE Bench -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 07:47:35 | MOVE Bench -> Board: Yunara (i:4.0) <-> Leona (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 07:47:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Kayle (i:4.0) | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 2 | 2-5 | 07:47:47 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 07:47:52 | MOVE Bench -> Board: Shen (i:4.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 07:48:02 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 2-6 | 07:48:06 | MOVE Bench -> Board: Kayle (i:4.0) <-> Leona (i:2.0) | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 2-7 | 07:48:14 | MOVE Bench -> Board: Leona (i:2.0) <-> Yunara (i:4.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 07:48:19 | MOVE Bench -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 07:48:27 | MOVE Bench -> Board: Kayle (i:4.0) <-> Leona (i:2.0) | None | — | 57 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 07:48:31 | MOVE Bench -> Board: Leona (i:2.0) <-> Yunara (i:4.0) | None | — | 57 | 4 | — | — | 0.0100 |  |
| Jogador 2 | 3-2 | 07:48:40 | VENDEU: Yunara (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 07:48:44 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 70 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-3 | 07:48:53 | VENDEU: Leona (i:2.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 07:48:57 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Sejuani (i:4.0) | None | — | 83 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-4 | 07:49:05 | VENDEU: Sejuani (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 07:49:10 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 96 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-5 | 07:49:18 | VENDEU: Master Yi (i:6.0) | None | — | 111 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 07:49:22 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vi (i:6.0) | None | — | 111 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 07:49:31 | VENDEU: Vi (i:6.0) | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 07:49:35 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Shen (i:4.0) | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 07:49:43 | PASSOU TURNO | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 07:49:56 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 07:50:00 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Vazio | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 07:50:10 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 07:50:14 | MOVE Bench -> Board: Tristana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 07:50:23 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 07:50:26 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Kog'Maw (i:6.0) | None | — | 166 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-4 | 07:50:35 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 07:50:39 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Tristana (i:6.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 07:50:47 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 07:50:51 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Sejuani (i:4.0) | None | — | 182 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-6 | 07:51:02 | VENDEU: Sejuani (i:4.0) | None | — | 196 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 07:51:11 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 07:51:16 | MOVE Bench -> Board: Tristana (i:6.0) <-> LeBlanc (i:4.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 07:51:23 | VENDEU: LeBlanc (i:4.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 07:51:27 | MOVE Bench -> Board: Azir (i:6.0) <-> Tristana (i:6.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 07:51:34 | VENDEU: Tristana (i:6.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 07:51:37 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Azir (i:6.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 07:51:44 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 07:51:47 | MOVE Bench -> Board: Ahri (i:8.0) <-> Azir (i:6.0) | None | — | 245 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 5-4 | 07:51:53 | VENDEU: Azir (i:6.0) | None | — | 258 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 07:51:57 | EQUIP_FROM_INVENTORY: TFT_Item_BrambleVest -> Ahri (i:8.0) (tabuleiro slot 7) | None | — | 258 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-5 | 07:52:02 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 07:52:05 | MOVE Bench -> Board: Azir (i:6.0) <-> Ahri (i:8.0) | None | — | 266 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 5-5 | 07:52:07 | MOVE Bench -> Board: Ahri (i:8.0) <-> Kog'Maw (i:6.0) | None | — | 266 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-6 | 07:52:13 | VENDEU: Kog'Maw (i:6.0) | None | — | 280 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 07:52:15 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Azir (i:6.0) | None | — | 280 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-7 | 07:52:21 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Azir (i:6.0) (tabuleiro slot 7) | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 07:52:24 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Shen (i:4.0) | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 07:52:26 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Shen (i:4.0) | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 07:52:31 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Azir (i:6.0) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 07:52:34 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Veigar (i:2.0) | None | — | 302 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 6-1 | 07:52:36 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 299 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-2 | 07:52:43 | VENDEU: Rammus (i:6.0) | None | — | 312 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-2 | 07:52:45 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-2 | 07:52:47 | VENDEU: Vi (i:6.0) | None | — | 312 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-3 | 07:52:52 | PASSOU TURNO | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-4 | 07:53:02 | PASSOU TURNO | None | — | 332 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 6-5 | 07:53:10 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 340 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-5 | 07:53:13 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Azir (i:6.0) | None | — | 340 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 6-5 | 07:53:15 | MOVE Bench -> Board: Azir (i:6.0) <-> Vazio | None | — | 340 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-6 | 07:53:20 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-6 | 07:53:23 | MOVE Bench -> Board: Krugue (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 348 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 6-6 | 07:53:26 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Ahri (i:8.0) | None | — | 348 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 6-7 | 07:53:32 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-7 | 07:53:34 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Krugue (i:6.0) | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 7-1 | 07:53:39 | PASSOU TURNO | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 7-2 | 07:53:47 | PASSOU TURNO | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 07:46:00 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 3 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 07:46:09 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 07:46:13 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-2 | 07:46:22 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 07:46:25 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Ornn (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 07:46:34 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 07:46:38 | MOVE Bench -> Board: Grompe (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-4 | 07:46:47 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 07:46:50 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 07:46:59 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 07:47:03 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 07:47:11 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-2 | 07:47:15 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 07:47:23 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-3 | 07:47:27 | MOVE Bench -> Board: Rammus (i:6.0) <-> Aronguejo (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 07:47:35 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 07:47:39 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 07:47:47 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 07:47:52 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 07:48:02 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 20 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 2-6 | 07:48:06 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 07:48:14 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 07:48:19 | MOVE Bench -> Board: Rammus (i:6.0) <-> Aronguejo (i:4.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 07:48:27 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 07:48:31 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 07:48:40 | VENDEU: Grompe (i:4.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 07:48:44 | MOVE Bench -> Board: Rammus (i:6.0) <-> Aronguejo (i:4.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 07:48:53 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 07:48:57 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 07:49:05 | VENDEU: Alistar (i:4.0) | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 07:49:10 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 07:49:18 | VENDEU: Sejuani (i:4.0) | None | — | 77 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 07:49:22 | VENDEU: Caitlyn (i:4.0) | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 07:49:31 | VENDEU: Yunara (i:4.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 07:49:35 | VENDEU: Vi (i:6.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 07:49:43 | VENDEU: Rammus (i:6.0) | None | — | 107 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 07:49:48 | VENDEU: Rengar (i:6.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 07:49:56 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 07:50:00 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 117 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 07:50:10 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 07:50:14 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 07:50:23 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 07:50:26 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 07:50:35 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 07:50:39 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 07:50:47 | VENDEU: Grompe (i:4.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 07:50:51 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Diana (i:6.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 07:51:02 | VENDEU: LeBlanc (i:4.0) | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 07:51:11 | VENDEU: Warwick (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 07:51:16 | MOVE Bench -> Board: Diana (i:6.0) <-> Hecarim (i:6.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 07:51:23 | VENDEU: Hecarim (i:6.0) | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 07:51:27 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Diana (i:6.0) | None | — | 188 | 5 | — | — | -0.0100 |  |
| Jogador 4 | ? | 07:46:00 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 4 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 07:46:09 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 07:46:13 | MOVE Bench -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 1-2 | 07:46:22 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 07:46:25 | MOVE Bench -> Board: Grompe (i:4.0) <-> Camille (i:2.0) | None | — | 1 | 0 | — | — | -0.0200 |  |
| Jogador 4 | 1-3 | 07:46:34 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 07:46:38 | MOVE Bench -> Board: Teemo (i:4.0) <-> Grompe (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 07:46:47 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 07:46:50 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 5 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 2-1 | 07:46:59 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-1 | 07:47:03 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 07:47:11 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-2 | 07:47:15 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Leona (i:2.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-3 | 07:47:23 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 07:47:27 | MOVE Bench -> Board: Leona (i:2.0) <-> Grompe (i:4.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 07:47:35 | MOVE Bench -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 07:47:39 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Leona (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 07:47:47 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 07:47:52 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 07:48:02 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 07:48:06 | MOVE Bench -> Board: Leona (i:2.0) <-> Grompe (i:4.0) | None | — | 31 | 2 | — | — | 0.0100 |  |
| Jogador 4 | 2-7 | 07:48:14 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 4 | 2-7 | 07:48:19 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 35 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 07:48:27 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 07:48:31 | MOVE Bench -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 07:48:40 | VENDEU: Teemo (i:4.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 07:48:44 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 07:48:53 | VENDEU: Kayle (i:4.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 07:48:57 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 07:49:05 | VENDEU: Yunara (i:4.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 07:49:10 | VENDEU: Elise (i:4.0) | None | — | 74 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 07:49:18 | VENDEU: LeBlanc (i:4.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 07:49:22 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Diana (i:6.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 07:49:31 | VENDEU: Alistar (i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 07:49:35 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 07:49:43 | VENDEU: Warwick (i:4.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 07:49:48 | VENDEU: Master Yi (i:6.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 07:49:56 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 07:50:00 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 07:50:10 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 126 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-2 | 07:50:14 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 123 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-3 | 07:50:23 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 132 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-3 | 07:50:26 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 130 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-4 | 07:50:35 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 07:50:39 | MOVE Bench -> Board: Yunara (i:8.0) <-> Leona (i:2.0) | None | — | 138 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-5 | 07:50:47 | VENDEU: Leona (i:2.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 07:50:51 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Yunara (i:8.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 07:51:02 | VENDEU: Yunara (i:8.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 07:51:11 | VENDEU: Azir (i:6.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 07:51:16 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 178 | 5 | — | — | 0.0200 |  |
| Jogador 4 | 5-1 | 07:51:23 | VENDEU: Tristana (i:6.0) | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 07:51:27 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Hecarim (i:6.0) | None | — | 191 | 5 | — | — | 0.0100 |  |
| Jogador 5 | ? | 07:46:00 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 5 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 07:46:09 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 07:46:13 | MOVE Bench -> Board: Elise (i:4.0) <-> Yorick (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 07:46:22 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 07:46:25 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Elise (i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 07:46:34 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 07:46:38 | MOVE Bench -> Board: Kayle (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 1 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-4 | 07:46:47 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 07:46:50 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 07:46:59 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 07:47:03 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kayle (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 07:47:11 | MOVE Bench -> Board: Kayle (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 07:47:15 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Tristana (i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 07:47:23 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kayle (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 07:47:27 | MOVE Bench -> Board: Kayle (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 07:47:35 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Elise (i:4.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 07:47:39 | MOVE Bench -> Board: Elise (i:4.0) <-> Kayle (i:4.0) | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 5 | 2-5 | 07:47:47 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 5 | 2-5 | 07:47:52 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 07:48:02 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 5 | 2-6 | 07:48:06 | MOVE Bench -> Board: Kayle (i:4.0) <-> Elise (i:4.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 5 | 2-7 | 07:48:14 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 07:48:19 | MOVE Bench -> Board: Grompe (i:4.0) <-> Kayle (i:4.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 07:48:27 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 57 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 07:48:31 | MOVE Bench -> Board: Kayle (i:4.0) <-> Tristana (i:6.0) | None | — | 57 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 07:48:40 | MOVE Bench -> Board: Tristana (i:6.0) <-> Grompe (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 07:48:44 | MOVE Bench -> Board: Grompe (i:4.0) <-> Kayle (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 07:48:53 | MOVE Bench -> Board: Kayle (i:4.0) <-> Tristana (i:6.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 07:48:57 | MOVE Bench -> Board: Tristana (i:6.0) <-> Grompe (i:4.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 07:49:05 | MOVE Bench -> Board: Grompe (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 07:49:10 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Kayle (i:4.0) | None | — | 91 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 07:49:18 | VENDEU: Cascalho (i:2.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 07:49:22 | MOVE Bench -> Board: Kayle (i:4.0) <-> Tristana (i:6.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 07:49:31 | VENDEU: Shen (i:4.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 07:49:35 | MOVE Bench -> Board: Tristana (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 115 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-7 | 07:49:43 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 07:49:48 | MOVE Bench -> Board: Elise (i:4.0) <-> Tristana (i:6.0) | None | — | 128 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-1 | 07:49:56 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 07:50:00 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kayle (i:4.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 07:50:10 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 07:50:14 | MOVE Bench -> Board: Kayle (i:4.0) <-> Elise (i:4.0) | None | — | 143 | 5 | — | — | -0.0100 |  |
| Jogador 6 | ? | 07:46:00 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 6 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 07:46:09 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 07:46:13 | MOVE Bench -> Board: Yunara (i:4.0) <-> Cascalho (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 07:46:22 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 07:46:25 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Yunara (i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 07:46:34 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 07:46:38 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Caitlyn (i:4.0) | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 6 | 1-4 | 07:46:47 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 07:46:50 | MOVE Bench -> Board: Rammus (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 07:46:59 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 07:47:03 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 07:47:11 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 07:47:15 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 10 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-3 | 07:47:23 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-3 | 07:47:27 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 07:47:35 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 25 | 1 | — | — | 0.0200 |  |
| Jogador 6 | 2-4 | 07:47:39 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 25 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-5 | 07:47:47 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 07:47:52 | MOVE Bench -> Board: Tristana (i:6.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 07:48:02 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 43 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 2-6 | 07:48:06 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 43 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 2-7 | 07:48:14 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kayle (i:4.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 07:48:19 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 07:48:27 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 68 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-1 | 07:48:31 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Yunara (i:4.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 07:48:40 | MOVE Bench -> Board: Yunara (i:4.0) <-> Rammus (i:6.0) | None | — | 82 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-2 | 07:48:44 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 82 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-3 | 07:48:53 | MOVE Bench -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 07:48:57 | MOVE Bench -> Board: Yunara (i:4.0) <-> Rammus (i:6.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 07:49:05 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 109 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-4 | 07:49:10 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 07:49:18 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 07:49:22 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 125 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-6 | 07:49:31 | VENDEU: Grompe (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 07:49:35 | MOVE Bench -> Board: Rammus (i:6.0) <-> Yunara (i:4.0) | None | — | 141 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-7 | 07:49:43 | VENDEU: Yunara (i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 07:49:48 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Caitlyn (i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 07:49:56 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 167 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 07:50:00 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 167 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-2 | 07:50:10 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 07:50:14 | MOVE Bench -> Board: Amumu (i:8.0) <-> Master Yi (i:6.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 07:50:23 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 07:50:26 | MOVE Bench -> Board: Rengar (i:6.0) <-> Amumu (i:8.0) | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 07:50:35 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 07:50:39 | MOVE Bench -> Board: Amumu (i:8.0) <-> Caitlyn (i:4.0) | None | — | 199 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-5 | 07:50:47 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 07:50:51 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rengar (i:6.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 07:51:02 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_BFSword -> Rengar (i:6.0) | None | — | 224 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-7 | 07:51:11 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 07:51:16 | MOVE Bench -> Board: Rengar (i:6.0) <-> Amumu (i:8.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 07:51:23 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Amumu (i:8.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 07:51:27 | MOVE Bench -> Board: Amumu (i:8.0) <-> Kha'Zix (i:6.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 07:51:34 | VENDEU: Caitlyn (i:4.0) | None | — | 269 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 07:51:37 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Kha'Zix (i:6.0) (banco slot 3) | None | — | 269 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 07:51:44 | VENDEU: Master Yi (i:6.0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 07:51:47 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Kha'Zix (i:6.0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 07:51:53 | VENDEU: Kha'Zix (i:6.0) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 07:51:57 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Tristana (i:6.0) (tabuleiro slot 24) | None | — | 302 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-5 | 07:52:02 | EQUIP_FROM_INVENTORY: TFT_Item_SpectralGauntlet -> Tristana (i:6.0) (tabuleiro slot 24) | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 07:52:05 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Tristana (i:6.0) | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 07:52:07 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Amumu (i:8.0) | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 07:52:13 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 323 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 07:52:15 | VENDEU: Cassiopeia (i:6.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 07:52:21 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Amumu (i:8.0) (tabuleiro slot 7) | None | — | 336 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-7 | 07:52:24 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Cascalho (i:2.0) | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 07:52:26 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 333 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 07:52:31 | VENDEU: Cassiopeia (i:6.0) | None | — | 347 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 07:52:34 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 07:52:36 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Amumu (i:8.0) | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 07:52:43 | VENDEU: Amumu (i:8.0) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 07:52:45 | EQUIP_FROM_INVENTORY: TFT_Item_RedBuff -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 07:52:47 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 07:52:52 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 370 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-3 | 07:52:54 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 367 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 07:52:57 | MOVE Bench -> Board: Krugue (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 367 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 07:53:02 | VENDEU: Kha'Zix (i:6.0) | None | — | 381 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 07:53:06 | EQUIP_FROM_INVENTORY: TFT_Item_RedBuff -> Krugue (i:6.0) (tabuleiro slot 7) | None | — | 381 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 07:53:10 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 387 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 07:53:13 | MOVE Bench -> Board: Gnar (i:10.0) <-> Krugue (i:6.0) | None | — | 387 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 07:53:15 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 387 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 07:53:20 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Gnar (i:10.0) (tabuleiro slot 7) | None | — | 398 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 07:53:23 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Gnar (i:10.0) (tabuleiro slot 7) | None | — | 398 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-6 | 07:53:26 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 395 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-7 | 07:53:32 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 403 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-7 | 07:53:34 | EQUIP_FROM_INVENTORY: DA_18_EmblemRapidfire -> Gnar (i:10.0) (tabuleiro slot 7) | None | — | 403 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 7-1 | 07:53:39 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 410 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-1 | 07:53:41 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Gnar (i:10.0) | None | — | 410 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 7-1 | 07:53:43 | MOVE Bench -> Board: Gnar (i:10.0) <-> Krugue (i:6.0) | None | — | 410 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-2 | 07:53:47 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 416 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-2 | 07:53:49 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Cassiopeia (i:6.0) | None | — | 416 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 7-2 | 07:53:51 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Gnar (i:10.0) | None | — | 416 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 07:46:00 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 7 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 07:46:09 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 07:46:13 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Akali (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 07:46:22 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 07:46:25 | MOVE Bench -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 07:46:34 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 07:46:38 | MOVE Bench -> Board: Veigar (i:2.0) <-> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 07:46:47 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 07:46:50 | MOVE Bench -> Board: Alistar (i:4.0) <-> Veigar (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 07:46:59 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 2-1 | 07:47:03 | MOVE Bench -> Board: Veigar (i:2.0) <-> Alistar (i:4.0) | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-2 | 07:47:11 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 07:47:15 | MOVE Bench -> Board: Alistar (i:4.0) <-> Elise (i:4.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 07:47:23 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 07:47:27 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Veigar (i:2.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 07:47:35 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 7 | 2-4 | 07:47:39 | MOVE Bench -> Board: Veigar (i:2.0) <-> Alistar (i:4.0) | None | — | 19 | 1 | — | — | 0.0100 |  |
| Jogador 7 | 2-5 | 07:47:47 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 07:47:52 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 23 | 1 | — | — | 0.0100 |  |
| Jogador 7 | 2-6 | 07:48:02 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 28 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 2-6 | 07:48:06 | MOVE Bench -> Board: Alistar (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 07:48:14 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 07:48:19 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Veigar (i:2.0) | None | — | 33 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 3-1 | 07:48:27 | MOVE Bench -> Board: Veigar (i:2.0) <-> Alistar (i:4.0) | None | — | 43 | 3 | — | — | 0.0100 |  |
| Jogador 7 | 3-1 | 07:48:31 | MOVE Bench -> Board: Alistar (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 07:48:40 | VENDEU: Elise (i:4.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 07:48:44 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Veigar (i:2.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 07:48:53 | VENDEU: Veigar (i:2.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 07:48:57 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 66 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-4 | 07:49:05 | VENDEU: Sejuani (i:4.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 07:49:10 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Alistar (i:4.0) | None | — | 78 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-5 | 07:49:18 | VENDEU: Alistar (i:4.0) | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 07:49:22 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 90 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-6 | 07:49:31 | VENDEU: Caitlyn (i:4.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 07:49:35 | VENDEU: Cassiopeia (i:6.0) | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 07:49:43 | VENDEU: Kog'Maw (i:6.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 07:49:48 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 07:49:56 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 07:50:00 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 07:50:10 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 07:50:14 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 128 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-3 | 07:50:23 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 136 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-3 | 07:50:26 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 07:50:35 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 07:50:39 | MOVE Bench -> Board: Rammus (i:6.0) <-> Alistar (i:4.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 07:50:47 | VENDEU: Sejuani (i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 07:50:51 | MOVE Bench -> Board: Alistar (i:4.0) <-> Rammus (i:6.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 07:51:02 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 167 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 07:51:11 | VENDEU: Yunara (i:4.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 07:51:16 | MOVE Bench -> Board: Rammus (i:6.0) <-> Alistar (i:4.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 07:51:23 | VENDEU: Alistar (i:4.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 07:51:27 | MOVE Bench -> Board: Soraka (i:8.0) <-> Rammus (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 07:51:34 | VENDEU: Aronguejo (i:4.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 07:51:37 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 07:51:44 | VENDEU: Fiddlesticks (i:6.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 07:51:47 | MOVE Bench -> Board: Rammus (i:6.0) <-> Soraka (i:8.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 07:51:53 | VENDEU: Soraka (i:8.0) | None | — | 234 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 07:51:57 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Hecarim (i:6.0) | None | — | 234 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 07:52:02 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 07:52:05 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rammus (i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 07:52:07 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 07:52:13 | VENDEU: Rammus (i:6.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 07:52:15 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Hecarim (i:6.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 07:52:21 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Hecarim (i:6.0) (tabuleiro slot 24) | None | — | 265 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 07:52:24 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 265 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 07:52:26 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Akali (i:2.0) | None | — | 265 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 07:52:31 | PASSOU TURNO | None | — | 275 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 07:52:43 | PASSOU TURNO | None | — | 287 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-3 | 07:52:52 | PASSOU TURNO | None | — | 299 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-4 | 07:53:02 | PASSOU TURNO | None | — | 310 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-5 | 07:53:10 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 319 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 07:53:13 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Vazio | None | — | 319 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 07:53:15 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 07:53:20 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 324 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 07:53:23 | MOVE Bench -> Board: Diana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 324 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-6 | 07:53:26 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Krugue (i:6.0) | None | — | 324 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-7 | 07:53:32 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Diana (i:6.0) (tabuleiro slot 7) | None | — | 335 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 07:53:34 | MOVE Bench -> Board: Krugue (i:6.0) <-> Diana (i:6.0) | None | — | 335 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 07:53:39 | MOVE Bench -> Board: Diana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 346 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 7-1 | 07:53:41 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Krugue (i:6.0) | None | — | 346 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 7-1 | 07:53:43 | PASSOU TURNO | None | — | 346 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-2 | 07:53:47 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rammus (i:6.0) | None | — | 359 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 7-2 | 07:53:49 | MOVE Bench -> Board: Rammus (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 359 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 7-2 | 07:53:51 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Diana (i:6.0) | None | — | 359 | 5 | — | — | 0.0100 |  |
| Jogador 8 | ? | 07:46:00 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 8 | ? | 07:46:04 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 07:46:09 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 07:46:13 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 1 | 0 | — | — | -0.0300 |  |
| Jogador 8 | 1-2 | 07:46:22 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 07:46:25 | MOVE Bench -> Board: Yorick (i:2.0) <-> Veigar (i:2.0) | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 1-3 | 07:46:34 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 07:46:38 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 07:46:47 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 07:46:50 | MOVE Bench -> Board: Teemo (i:4.0) <-> Leona (i:2.0) | None | — | 6 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 2-1 | 07:46:59 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-1 | 07:47:03 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 9 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-2 | 07:47:11 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 07:47:15 | MOVE Bench -> Board: Teemo (i:4.0) <-> Yorick (i:2.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 07:47:23 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 2-3 | 07:47:27 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 07:47:35 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 07:47:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 07:47:47 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 07:47:52 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 07:48:02 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 29 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 2-6 | 07:48:06 | MOVE Bench -> Board: Teemo (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 29 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 2-7 | 07:48:14 | COMPROU: Lillia (Custo 4 \| i:8.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 07:48:19 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 07:48:27 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 8 | 3-1 | 07:48:31 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 37 | 3 | — | — | 0.0200 |  |
| Jogador 8 | 3-2 | 07:48:40 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 42 | 3 | — | — | 0.0100 |  |
| Jogador 8 | 3-2 | 07:48:44 | MOVE Bench -> Board: Teemo (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 07:48:53 | VENDEU: Yorick (i:2.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 07:48:57 | VENDEU: Cassiopeia (i:6.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 07:49:05 | VENDEU: Vi (i:6.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 07:49:10 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 07:49:18 | VENDEU: Leona (i:2.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 07:49:22 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Kha'Zix (i:6.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 07:49:31 | VENDEU: Diana (i:6.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 07:49:35 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Teemo (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 07:49:43 | VENDEU: Teemo (i:4.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 07:49:48 | MOVE Bench -> Board: Lillia (i:8.0) <-> Rubrivira (i:8.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 07:49:56 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 07:50:00 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 07:50:10 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 07:50:14 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 07:50:23 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 07:50:26 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 07:50:35 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 07:50:39 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Lillia (i:8.0) | None | — | 132 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 4-5 | 07:50:47 | VENDEU: LeBlanc (i:4.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 07:50:51 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 07:51:02 | VENDEU: Teemo (i:4.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 07:51:11 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 07:51:16 | VENDEU: Tristana (i:6.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 07:51:23 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 07:51:27 | VENDEU: Vi (i:6.0) | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 07:51:34 | VENDEU: Diana (i:6.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 07:51:37 | VENDEU: Hecarim (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 07:51:44 | VENDEU: Rammus (i:6.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 07:51:47 | MOVE Bench -> Board: Lillia (i:8.0) <-> Sivir (i:8.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 07:51:53 | VENDEU: Cassiopeia (i:6.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 07:51:57 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 223 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 24 | 24 | 120 | 24 | 20 | 48 | 0 | 0/50 |
| Jogador 2 | 42 | 42 | 210 | 42 | 32 | 84 | 0 | 0/67 |
| Jogador 3 | 27 | 27 | 135 | 27 | 23 | 53 | 0 | 0/51 |
| Jogador 4 | 27 | 27 | 135 | 27 | 23 | 53 | 0 | 0/46 |
| Jogador 5 | 21 | 21 | 105 | 21 | 17 | 42 | 0 | 0/63 |
| Jogador 6 | 42 | 42 | 210 | 42 | 35 | 92 | 0 | 0/42 |
| Jogador 7 | 42 | 42 | 210 | 42 | 41 | 85 | 0 | 0/78 |
| Jogador 8 | 30 | 30 | 150 | 30 | 26 | 59 | 0 | 0/42 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | 72 | 72 | 0 | 70 | 0 | 72 | 72 | 72 | 16/17 |
| Jogador 2 | 126 | 126 | 126 | 0 | 117 | 0 | 126 | 126 | 126 | 21/22 |
| Jogador 3 | 80 | 80 | 80 | 0 | 80 | 0 | 80 | 80 | 80 | 21/22 |
| Jogador 4 | 80 | 80 | 80 | 0 | 79 | 0 | 80 | 80 | 80 | 23/24 |
| Jogador 5 | 63 | 63 | 63 | 0 | 63 | 0 | 63 | 63 | 63 | 11/12 |
| Jogador 6 | 134 | 134 | 134 | 0 | 116 | 0 | 134 | 134 | 134 | 21/22 |
| Jogador 7 | 134 | 134 | 134 | 0 | 128 | 0 | 134 | 134 | 134 | 22/14 |
| Jogador 8 | 89 | 89 | 89 | 0 | 89 | 0 | 89 | 89 | 89 | 23/24 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.01809396967291832 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005277404095977545 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 6 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +cfc9d52e-f119-4fc9-8ced-569ac7071cb6 / -— |
| Jogador 1 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.000716749404091388 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +6465b229-8025-4e7d-94de-1cd49fa76167 / -— |
| Jogador 1 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016971340402960777 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033876574598252773 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0004246277385391295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006090867682360113 | 2.379948854446411 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0004246277385391295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 18 | PASS | UNKNOWN | 100.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 19 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0015631208661943674 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01235043816268444 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 21 | PASS | UNKNOWN | 95.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.579948902130127 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 22 | BUY | UNKNOWN | 89.0 | 4 | 21 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016408726572990417 | 0.0 | 0.0 | +d01cae02-d8ba-491e-841f-bf3120953933 / -— |
| Jogador 1 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0004246277385391295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 24 | PASS | UNKNOWN | 89.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012768370099365711 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011385687394067645 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 27 | PASS | UNKNOWN | 89.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.579948902130127 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 28 | BUY | UNKNOWN | 83.0 | 5 | 33 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +2fd4f2d8-6e40-439a-a96d-3e49e05779ad / -— |
| Jogador 1 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 30 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00037477645673789084 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 30 | PASS | UNKNOWN | 83.0 | 5 | 30 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 31 | BUY | UNKNOWN | 77.0 | 5 | 39 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +07130d94-c79f-4052-b3e9-7f867421f01b / -— |
| Jogador 1 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 37 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00041511180461384356 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 33 | PASS | UNKNOWN | 77.0 | 5 | 37 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 34 | BUY | UNKNOWN | 77.0 | 5 | 46 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +7c218f01-e884-46da-8a1a-2d2db27a5ff1 / -— |
| Jogador 1 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 43 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001427873969078064 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 36 | PASS | UNKNOWN | 77.0 | 5 | 43 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5827829837799072 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 37 | SELL | UNKNOWN | 67.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -cfc9d52e-f119-4fc9-8ced-569ac7071cb6 |
| Jogador 1 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010833819396793842 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 39 | PASS | UNKNOWN | 67.0 | 5 | 55 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 40 | SELL | UNKNOWN | 56.0 | 5 | 68 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -07130d94-c79f-4052-b3e9-7f867421f01b |
| Jogador 1 | 3-3 | 41 | SELL | UNKNOWN | 56.0 | 5 | 70 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -d01cae02-d8ba-491e-841f-bf3120953933 |
| Jogador 1 | 3-3 | 42 | PASS | UNKNOWN | 56.0 | 5 | 73 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8751003742218018 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 43 | SELL | UNKNOWN | 45.0 | 5 | 86 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2fd4f2d8-6e40-439a-a96d-3e49e05779ad |
| Jogador 1 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 45.0 | 5 | 89 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001857370720244944 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 45 | PASS | UNKNOWN | 45.0 | 5 | 89 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 46 | SELL | UNKNOWN | 45.0 | 5 | 102 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -ba82e61e-9068-4e02-b710-5419c194d2ff |
| Jogador 1 | 3-5 | 47 | BUY | UNKNOWN | 45.0 | 5 | 103 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +727765c8-7f02-491e-a6da-12b0dab59f6d / -— |
| Jogador 1 | 3-5 | 48 | PASS | UNKNOWN | 45.0 | 5 | 101 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 49 | SELL | UNKNOWN | 35.0 | 5 | 114 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -727765c8-7f02-491e-a6da-12b0dab59f6d |
| Jogador 1 | 3-6 | 50 | CRAFT_AND_EQUIP | UNKNOWN | 35.0 | 5 | 116 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0024354620836675167 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 51 | PASS | UNKNOWN | 35.0 | 5 | 116 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 52 | BUY | UNKNOWN | 35.0 | 5 | 127 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7306c9be-466e-498c-819e-274ff070c72b / -— |
| Jogador 1 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 35.0 | 5 | 123 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010847393423318863 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 54 | PASS | UNKNOWN | 35.0 | 5 | 123 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 55 | SELL | UNKNOWN | 35.0 | 5 | 133 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7c218f01-e884-46da-8a1a-2d2db27a5ff1 |
| Jogador 1 | 4-1 | 56 | EQUIP_FROM_INVENTORY | UNKNOWN | 35.0 | 5 | 136 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0036528492346405983 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 57 | PASS | UNKNOWN | 35.0 | 5 | 136 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.864036798477173 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 58 | BUY | UNKNOWN | 23.0 | 6 | 146 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5af104f2-7959-4ca5-91a9-7d44494532ea / -— |
| Jogador 1 | 4-2 | 59 | BUY | UNKNOWN | 23.0 | 6 | 143 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b750b244-a898-479e-9a8e-f30a3f4b0005 / -— |
| Jogador 1 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 23.0 | 6 | 141 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014774010051041842 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 61 | BUY | UNKNOWN | 12.0 | 6 | 152 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6388773b-0e99-40a9-8d68-895dcf16fce6 / -— |
| Jogador 1 | 4-3 | 62 | BUY | UNKNOWN | 12.0 | 6 | 149 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5920dc34-fc7a-4b87-88cd-2fa9ea29f4d1 / -— |
| Jogador 1 | 4-3 | 63 | PASS | UNKNOWN | 12.0 | 6 | 147 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.850498914718628 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 64 | BUY | UNKNOWN | 12.0 | 6 | 158 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a7893c5d-2faa-4292-9240-f3cc5813151e / -— |
| Jogador 1 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 156 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012504899874329567 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 66 | PASS | UNKNOWN | 12.0 | 6 | 156 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 67 | SELL | UNKNOWN | 12.0 | 6 | 166 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b750b244-a898-479e-9a8e-f30a3f4b0005 |
| Jogador 1 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 168 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005352868232876062 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 69 | PASS | UNKNOWN | 12.0 | 6 | 168 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 70 | SELL | UNKNOWN | 1.0 | 6 | 178 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb |
| Jogador 1 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 1.0 | 6 | 179 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014959798194468021 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 72 | PASS | UNKNOWN | 1.0 | 6 | 179 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6251003742218018 | -0.7142857313156128 | +— / -24247863-54d4-4674-86e9-9a45609a440e,3a43ff36-dccd-49a7-92d8-0b01e739ea89,5920dc34-fc7a-4b87-88cd-2fa9ea29f4d1,5af104f2-7959-4ca5-91a9-7d44494532ea,6388773b-0e99-40a9-8d68-895dcf16fce6,6465b229-8025-4e7d-94de-1cd49fa76167,7306c9be-466e-498c-819e-274ff070c72b,a7893c5d-2faa-4292-9240-f3cc5813151e |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.0012451701331883669 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019295666366815567 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006997344084084034 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0026121039409190416 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0003694284532684833 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 / -— |
| Jogador 2 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016888165846467018 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3eefd13b-5716-4917-a616-c3589f115098 / -— |
| Jogador 2 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01785220205783844 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004433120600879192 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01411709189414978 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 18 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8c364966-f97c-4f54-b087-ddd182a9f8ea / -— |
| Jogador 2 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005808830261230469 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 21 | PASS | UNKNOWN | 100.0 | 4 | 11 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7370495796203613 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 22 | BUY | UNKNOWN | 100.0 | 4 | 19 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d1840f93-35b0-4e88-b58e-eea7267beedc / -— |
| Jogador 2 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.003941284958273172 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 24 | PASS | UNKNOWN | 100.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004208583850413561 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010058693587779999 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 27 | PASS | UNKNOWN | 100.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.637049674987793 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 28 | BUY | UNKNOWN | 100.0 | 5 | 33 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +97fc5647-5995-4f21-aa03-13454546919a / -— |
| Jogador 2 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001081817434169352 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 30 | PASS | UNKNOWN | 100.0 | 5 | 30 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7043678760528564 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 31 | BUY | UNKNOWN | 100.0 | 5 | 41 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +729ccd5b-adc5-4bca-9523-dcb532e93ecb / -— |
| Jogador 2 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 38 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011489353142678738 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 33 | PASS | UNKNOWN | 100.0 | 5 | 38 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 34 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 48 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0015268482966348529 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 48 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019916915334761143 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 36 | PASS | UNKNOWN | 100.0 | 5 | 48 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5870494842529297 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 57 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001535154995508492 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 57 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011981859803199768 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 39 | PASS | UNKNOWN | 91.0 | 5 | 57 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.76159405708313 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 40 | SELL | UNKNOWN | 91.0 | 5 | 68 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 |
| Jogador 2 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 70 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007369162514805794 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 42 | PASS | UNKNOWN | 91.0 | 5 | 70 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 43 | SELL | UNKNOWN | 91.0 | 5 | 82 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e0168c63-e704-4dde-8311-b514c6f4093b |
| Jogador 2 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 83 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006237432360649109 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 45 | PASS | UNKNOWN | 91.0 | 5 | 83 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 46 | SELL | UNKNOWN | 91.0 | 5 | 94 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -de00430a-8a57-423c-887c-317d53c2cdd3 |
| Jogador 2 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007368112914264202 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 48 | PASS | UNKNOWN | 91.0 | 5 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 49 | SELL | UNKNOWN | 91.0 | 5 | 108 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8c364966-f97c-4f54-b087-ddd182a9f8ea |
| Jogador 2 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 111 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 51 | PASS | UNKNOWN | 91.0 | 5 | 111 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 52 | SELL | UNKNOWN | 91.0 | 5 | 123 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3eefd13b-5716-4917-a616-c3589f115098 |
| Jogador 2 | 3-7 | 53 | CRAFT_AND_EQUIP | UNKNOWN | 91.0 | 5 | 126 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0026786555536091328 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 54 | PASS | UNKNOWN | 91.0 | 5 | 126 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 55 | PASS | UNKNOWN | 91.0 | 5 | 137 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 56 | PASS | UNKNOWN | 91.0 | 5 | 137 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 57 | PASS | UNKNOWN | 91.0 | 5 | 137 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.933654546737671 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 58 | BUY | UNKNOWN | 91.0 | 6 | 150 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3fdd5708-2e07-4636-a598-d872f57e1c16 / -— |
| Jogador 2 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 91.0 | 6 | 147 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004418459255248308 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 60 | PASS | UNKNOWN | 91.0 | 6 | 147 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.933654546737671 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 61 | BUY | UNKNOWN | 91.0 | 6 | 161 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +104aaac3-252c-4c1b-9ad8-fc10a35c6cda / -— |
| Jogador 2 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 91.0 | 6 | 158 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 5.829488713970932e-08 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 63 | PASS | UNKNOWN | 91.0 | 6 | 158 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 64 | BUY | UNKNOWN | 80.0 | 6 | 168 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +696f53ae-1413-47cc-b491-9870b7bcba51 / -— |
| Jogador 2 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 166 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012338252738118172 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 66 | PASS | UNKNOWN | 80.0 | 6 | 166 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 67 | BUY | UNKNOWN | 80.0 | 6 | 176 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +42cf45df-f7dd-418d-a241-d89e69523352 / -— |
| Jogador 2 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 173 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 1.584610913596407e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 69 | PASS | UNKNOWN | 80.0 | 6 | 173 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 70 | BUY | UNKNOWN | 80.0 | 6 | 184 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +262702a6-b710-4129-9dc6-0c1a04514ff9 / -— |
| Jogador 2 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 182 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012483865953981876 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 72 | PASS | UNKNOWN | 80.0 | 6 | 182 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.933654546737671 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 73 | SELL | UNKNOWN | 80.0 | 6 | 194 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -696f53ae-1413-47cc-b491-9870b7bcba51 |
| Jogador 2 | 4-7 | 74 | PASS | UNKNOWN | 80.0 | 6 | 196 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 75 | SELL | UNKNOWN | 80.0 | 6 | 207 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3fdd5708-2e07-4636-a598-d872f57e1c16 |
| Jogador 2 | 5-1 | 76 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 210 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00015352662012446672 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 77 | PASS | UNKNOWN | 80.0 | 6 | 210 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.00514817237854 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 78 | SELL | UNKNOWN | 80.0 | 6 | 222 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -262702a6-b710-4129-9dc6-0c1a04514ff9 |
| Jogador 2 | 5-2 | 79 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 224 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 80 | PASS | UNKNOWN | 80.0 | 6 | 224 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 81 | SELL | UNKNOWN | 80.0 | 6 | 236 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -104aaac3-252c-4c1b-9ad8-fc10a35c6cda |
| Jogador 2 | 5-3 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 80.0 | 6 | 239 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.003368564648553729 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 83 | PASS | UNKNOWN | 80.0 | 6 | 239 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 84 | BUY | UNKNOWN | 65.0 | 6 | 249 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c7762d7d-bcfa-4694-a3fc-038d7242207f / -— |
| Jogador 2 | 5-4 | 85 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 245 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.019268959760665894 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 86 | PASS | UNKNOWN | 65.0 | 6 | 245 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 87 | SELL | UNKNOWN | 65.0 | 6 | 255 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -42cf45df-f7dd-418d-a241-d89e69523352 |
| Jogador 2 | 5-5 | 88 | EQUIP_FROM_INVENTORY | UNKNOWN | 65.0 | 6 | 258 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.009133863262832165 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 89 | PASS | UNKNOWN | 65.0 | 6 | 258 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 90 | BUY | UNKNOWN | 50.0 | 6 | 269 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7f9f3188-2482-4518-9fd2-34f0ea1527a9 / -— |
| Jogador 2 | 5-6 | 91 | MOVE_BENCH | UNKNOWN | 50.0 | 6 | 266 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007268958725035191 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 92 | MOVE_BENCH | UNKNOWN | 50.0 | 6 | 266 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00838487409055233 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 93 | PASS | UNKNOWN | 50.0 | 6 | 266 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9117231369018555 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 94 | SELL | UNKNOWN | 50.0 | 6 | 277 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -97fc5647-5995-4f21-aa03-13454546919a |
| Jogador 2 | 5-7 | 95 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 280 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.01177720446139574 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 96 | PASS | UNKNOWN | 50.0 | 6 | 280 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 97 | EQUIP_FROM_INVENTORY | UNKNOWN | 50.0 | 6 | 290 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0007645112928003073 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 290 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0016543474048376083 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 99 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 290 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0021223954390734434 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 100 | PASS | UNKNOWN | 50.0 | 6 | 290 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0716686248779297 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 101 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 302 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0019985574763268232 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 102 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 302 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.009711410850286484 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 103 | BUY | UNKNOWN | 50.0 | 6 | 302 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +08731924-b808-4070-8c85-2c747847d835 / -— |
| Jogador 2 | 6-2 | 104 | PASS | UNKNOWN | 50.0 | 6 | 299 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.950000047683716 | 0.0 | +— / -— |
| Jogador 2 | 6-3 | 105 | SELL | UNKNOWN | 33.0 | 6 | 309 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -08731924-b808-4070-8c85-2c747847d835 |
| Jogador 2 | 6-3 | 106 | BUY | UNKNOWN | 33.0 | 6 | 312 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +85fb6db6-e1b0-4fa1-b99a-2f205305ef0b / -— |
| Jogador 2 | 6-3 | 107 | SELL | UNKNOWN | 33.0 | 6 | 309 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -85fb6db6-e1b0-4fa1-b99a-2f205305ef0b |
| Jogador 2 | 6-3 | 108 | PASS | UNKNOWN | 33.0 | 6 | 312 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-4 | 109 | PASS | UNKNOWN | 33.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-4 | 110 | PASS | UNKNOWN | 33.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-4 | 111 | PASS | UNKNOWN | 33.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-4 | 112 | PASS | UNKNOWN | 33.0 | 6 | 322 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-5 | 113 | PASS | UNKNOWN | 33.0 | 6 | 332 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.00632306607440114 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-5 | 114 | PASS | UNKNOWN | 33.0 | 6 | 332 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-5 | 115 | PASS | UNKNOWN | 33.0 | 6 | 332 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.950000047683716 | 0.0 | +— / -— |
| Jogador 2 | 6-6 | 116 | BUY | UNKNOWN | 16.0 | 7 | 343 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6b7f5603-ce44-4b91-8a3e-939c4fbb26ac / -— |
| Jogador 2 | 6-6 | 117 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 340 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010120292194187641 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-6 | 118 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 340 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0004914745222777128 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-6 | 119 | PASS | UNKNOWN | 16.0 | 7 | 340 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 2 | 6-7 | 120 | BUY | UNKNOWN | 16.0 | 7 | 351 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c4ec99e0-d973-42e9-a20e-1a9e7f5bf89a / -— |
| Jogador 2 | 6-7 | 121 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 348 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.016114406287670135 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-7 | 122 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 348 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006119702477008104 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-7 | 123 | PASS | UNKNOWN | 16.0 | 7 | 348 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-1 | 124 | BUY | UNKNOWN | 16.0 | 7 | 358 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8c4772c9-83f1-4021-b83f-a9ff1773bea0 / -— |
| Jogador 2 | 7-1 | 125 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 355 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0019999349024146795 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-1 | 126 | PASS | UNKNOWN | 16.0 | 7 | 355 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | -3.0 | 0.4285714328289032 | +— / -561fb9a8-e987-4935-b11c-6c6104ced65d,6b7f5603-ce44-4b91-8a3e-939c4fbb26ac,729ccd5b-adc5-4bca-9523-dcb532e93ecb,7f9f3188-2482-4518-9fd2-34f0ea1527a9,8c4772c9-83f1-4021-b83f-a9ff1773bea0,c4ec99e0-d973-42e9-a20e-1a9e7f5bf89a,c7762d7d-bcfa-4694-a3fc-038d7242207f,d1840f93-35b0-4e88-b58e-eea7267beedc,fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.025681883096694946 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007957697845995426 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004475773777812719 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0002267426170874387 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014840695075690746 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009305008687078953 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c70251e8-af44-4466-808f-d49e9e5f57e9 / -— |
| Jogador 3 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +70d8224e-5996-4629-b4f6-761ef5f01525 / -— |
| Jogador 3 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005886596045456827 | -2.579948902130127 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 16 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 4 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010768619365990162 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 18 | PASS | UNKNOWN | 94.0 | 4 | 4 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 19 | BUY | UNKNOWN | 94.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +29f10cb7-6575-47ca-b583-057992a08253 / -— |
| Jogador 3 | 2-3 | 20 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +475e5206-4f54-4bbb-9db9-99d1895f0887 / -— |
| Jogador 3 | 2-3 | 21 | PASS | UNKNOWN | 94.0 | 4 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.4621171951293945 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 22 | BUY | UNKNOWN | 94.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +4c8a9a18-68d8-4672-a96d-bb09816257dc / -— |
| Jogador 3 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0001736423437250778 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 24 | PASS | UNKNOWN | 94.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 25 | BUY | UNKNOWN | 94.0 | 4 | 15 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +cdb48eea-209d-4833-9a68-79df61990332 / -— |
| Jogador 3 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00025563425151631236 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 27 | PASS | UNKNOWN | 94.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 28 | BUY | UNKNOWN | 88.0 | 5 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d97b6383-1870-48d1-a9b8-6a8ce153c9ce / -— |
| Jogador 3 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0027382471598684788 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 30 | PASS | UNKNOWN | 88.0 | 5 | 16 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5355021953582764 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 31 | BUY | UNKNOWN | 81.0 | 5 | 23 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0051080649718642235 | 0.0 | 0.0 | +79786887-d318-4836-b2f0-c0f03e86cbe5 / -— |
| Jogador 3 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 20 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0014559468254446983 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 33 | PASS | UNKNOWN | 81.0 | 5 | 20 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 34 | BUY | UNKNOWN | 81.0 | 5 | 28 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c3f8419e-a450-4247-bb65-8de8dba1c8ee / -— |
| Jogador 3 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 25 | 2 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002270574914291501 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 36 | PASS | UNKNOWN | 81.0 | 5 | 25 | 2 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 33 | 3 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003290879772976041 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 33 | 3 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000448313367087394 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 39 | PASS | UNKNOWN | 81.0 | 5 | 33 | 3 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 40 | SELL | UNKNOWN | 81.0 | 5 | 43 | 4 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -ab6084b0-65df-4a70-8591-687b320d98b6 |
| Jogador 3 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 45 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002270574914291501 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 42 | PASS | UNKNOWN | 81.0 | 5 | 45 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5370495319366455 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 43 | BUY | UNKNOWN | 72.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +fe8191d8-bc21-499a-aff7-31c3ca9b2e64 / -— |
| Jogador 3 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 52 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022212581243366003 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 45 | PASS | UNKNOWN | 72.0 | 5 | 52 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 46 | SELL | UNKNOWN | 72.0 | 5 | 62 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -fe8191d8-bc21-499a-aff7-31c3ca9b2e64 |
| Jogador 3 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 64 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0015178925823420286 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 48 | PASS | UNKNOWN | 72.0 | 5 | 64 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 49 | SELL | UNKNOWN | 72.0 | 5 | 75 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -70d8224e-5996-4629-b4f6-761ef5f01525 |
| Jogador 3 | 3-6 | 50 | SELL | UNKNOWN | 72.0 | 5 | 77 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -475e5206-4f54-4bbb-9db9-99d1895f0887 |
| Jogador 3 | 3-6 | 51 | PASS | UNKNOWN | 72.0 | 5 | 79 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 52 | SELL | UNKNOWN | 62.0 | 5 | 89 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d97b6383-1870-48d1-a9b8-6a8ce153c9ce |
| Jogador 3 | 3-7 | 53 | SELL | UNKNOWN | 62.0 | 5 | 91 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c3f8419e-a450-4247-bb65-8de8dba1c8ee |
| Jogador 3 | 3-7 | 54 | PASS | UNKNOWN | 62.0 | 5 | 94 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 55 | SELL | UNKNOWN | 62.0 | 5 | 104 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -29f10cb7-6575-47ca-b583-057992a08253 |
| Jogador 3 | 4-1 | 56 | SELL | UNKNOWN | 62.0 | 5 | 107 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4c8a9a18-68d8-4672-a96d-bb09816257dc |
| Jogador 3 | 4-1 | 57 | PASS | UNKNOWN | 62.0 | 5 | 110 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7640366554260254 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 58 | BUY | UNKNOWN | 50.0 | 6 | 121 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +974a1c04-fd6f-4b0c-9c56-6507bb8bbfa0 / -— |
| Jogador 3 | 4-2 | 59 | BUY | UNKNOWN | 50.0 | 6 | 119 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9bd6852a-b7a4-468c-a8cc-5318f7906eae / -— |
| Jogador 3 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 50.0 | 6 | 117 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019441250478848815 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 61 | BUY | UNKNOWN | 50.0 | 6 | 128 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +395ae945-c8a2-4d80-98a4-5eb6887b8f78 / -— |
| Jogador 3 | 4-3 | 62 | BUY | UNKNOWN | 50.0 | 6 | 124 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3f488391-7117-4e28-b6cc-7416722351d4 / -— |
| Jogador 3 | 4-3 | 63 | PASS | UNKNOWN | 50.0 | 6 | 121 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9617230892181396 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 64 | BUY | UNKNOWN | 50.0 | 6 | 133 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f4173576-aa2e-4a93-94ec-ecd49d90d2b7 / -— |
| Jogador 3 | 4-4 | 65 | BUY | UNKNOWN | 50.0 | 6 | 130 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +bb2e33e3-fe6f-4344-b113-aeba7ace7a2d / -— |
| Jogador 3 | 4-4 | 66 | PASS | UNKNOWN | 50.0 | 6 | 128 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 67 | BUY | UNKNOWN | 50.0 | 6 | 139 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +11b28280-bb53-4ca7-81b7-5ce8705303a5 / -— |
| Jogador 3 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 50.0 | 6 | 136 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013618329539895058 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 69 | PASS | UNKNOWN | 50.0 | 6 | 136 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 70 | SELL | UNKNOWN | 38.0 | 6 | 146 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9bd6852a-b7a4-468c-a8cc-5318f7906eae |
| Jogador 3 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 148 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0023080301471054554 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 72 | PASS | UNKNOWN | 38.0 | 6 | 148 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7640366554260254 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 73 | SELL | UNKNOWN | 26.0 | 6 | 159 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -bb2e33e3-fe6f-4344-b113-aeba7ace7a2d |
| Jogador 3 | 4-7 | 74 | PASS | UNKNOWN | 26.0 | 6 | 161 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 75 | SELL | UNKNOWN | 26.0 | 6 | 172 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -974a1c04-fd6f-4b0c-9c56-6507bb8bbfa0 |
| Jogador 3 | 5-1 | 76 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 174 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0007702901493757963 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 77 | PASS | UNKNOWN | 26.0 | 6 | 174 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8499999046325684 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 78 | SELL | UNKNOWN | 11.0 | 6 | 185 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3f488391-7117-4e28-b6cc-7416722351d4 |
| Jogador 3 | 5-2 | 79 | MOVE_BENCH | UNKNOWN | 11.0 | 6 | 188 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0066650849767029285 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 80 | PASS | UNKNOWN | 11.0 | 6 | 188 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.799999952316284 | -0.4285714328289032 | +— / -11b28280-bb53-4ca7-81b7-5ce8705303a5,36f58657-5835-4389-95e9-a7d26464c2aa,395ae945-c8a2-4d80-98a4-5eb6887b8f78,405de1b8-45c1-4b7f-b044-f12b819507c3,54a7d128-a897-4695-8240-9583c367fe28,79786887-d318-4836-b2f0-c0f03e86cbe5,8a68772c-3f02-4f2e-882b-4fa69fbb6750,c70251e8-af44-4466-808f-d49e9e5f57e9,cdb48eea-209d-4833-9a68-79df61990332,f4173576-aa2e-4a93-94ec-ecd49d90d2b7 |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.025681883096694946 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007957697845995426 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004475773777812719 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015382981859147549 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0002093390212394297 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +838eb81f-88a4-41a2-b2e5-7d6784d86773 / -— |
| Jogador 4 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015743037685751915 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0003896908601745963 | -2.2605204582214355 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 16 | BUY | UNKNOWN | 96.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 17 | BUY | UNKNOWN | 96.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e989a0cc-848a-4c45-b153-315877aee8f7 / -— |
| Jogador 4 | 2-2 | 18 | PASS | UNKNOWN | 96.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.471512794494629 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 19 | BUY | UNKNOWN | 91.0 | 4 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +9db562a0-c8a9-4291-8623-b7b6afbf2606 / -— |
| Jogador 4 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012174761854112148 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 21 | PASS | UNKNOWN | 91.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 22 | BUY | UNKNOWN | 91.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +0b62545c-1de0-47d8-bb4c-119f7e1526b3 / -— |
| Jogador 4 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 13 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0037010572850704193 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 24 | PASS | UNKNOWN | 91.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0037010572850704193 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 27 | PASS | UNKNOWN | 91.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 28 | BUY | UNKNOWN | 91.0 | 5 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a / -— |
| Jogador 4 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002663119463250041 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 30 | PASS | UNKNOWN | 91.0 | 5 | 25 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 31 | BUY | UNKNOWN | 91.0 | 5 | 34 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +5e247068-fe03-467e-9e7d-ab85ade7fdae / -— |
| Jogador 4 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 31 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012630460783839226 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 33 | PASS | UNKNOWN | 91.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 34 | BUY | UNKNOWN | 91.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +31aa0a5f-4d66-48c2-b6d4-b76ac220c752 / -— |
| Jogador 4 | 3-1 | 35 | BUY | UNKNOWN | 91.0 | 5 | 37 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6bbf1aa9-e129-45c6-8668-699425d97c5d / -— |
| Jogador 4 | 3-1 | 36 | PASS | UNKNOWN | 91.0 | 5 | 35 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 37 | BUY | UNKNOWN | 81.0 | 5 | 43 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +421bcbcb-ecb2-4af8-88d4-7be6cd284d27 / -— |
| Jogador 4 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 40 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 2.2567481209989637e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 39 | PASS | UNKNOWN | 81.0 | 5 | 40 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 40 | SELL | UNKNOWN | 81.0 | 5 | 50 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -df71e10d-846b-4b12-8eb4-53633834303f |
| Jogador 4 | 3-3 | 41 | BUY | UNKNOWN | 81.0 | 5 | 52 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +409b32b9-5280-4d79-b5b2-871ed597ba56 / -— |
| Jogador 4 | 3-3 | 42 | PASS | UNKNOWN | 81.0 | 5 | 50 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 43 | SELL | UNKNOWN | 70.0 | 5 | 60 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -409b32b9-5280-4d79-b5b2-871ed597ba56 |
| Jogador 4 | 3-4 | 44 | BUY | UNKNOWN | 70.0 | 5 | 62 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7fd03119-ac82-49e1-b3bb-3a0caa31011f / -— |
| Jogador 4 | 3-4 | 45 | PASS | UNKNOWN | 70.0 | 5 | 60 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 46 | SELL | UNKNOWN | 70.0 | 5 | 70 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -7fd03119-ac82-49e1-b3bb-3a0caa31011f |
| Jogador 4 | 3-5 | 47 | SELL | UNKNOWN | 70.0 | 5 | 72 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e989a0cc-848a-4c45-b153-315877aee8f7 |
| Jogador 4 | 3-5 | 48 | PASS | UNKNOWN | 70.0 | 5 | 74 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 49 | SELL | UNKNOWN | 70.0 | 5 | 85 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9db562a0-c8a9-4291-8623-b7b6afbf2606 |
| Jogador 4 | 3-6 | 50 | CRAFT_AND_EQUIP | UNKNOWN | 70.0 | 5 | 87 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.00125425576698035 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 51 | PASS | UNKNOWN | 70.0 | 5 | 87 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 52 | SELL | UNKNOWN | 59.0 | 5 | 97 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6bbf1aa9-e129-45c6-8668-699425d97c5d |
| Jogador 4 | 3-7 | 53 | BUY | UNKNOWN | 59.0 | 5 | 99 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +eab06dbd-05d4-43b6-88f0-e6abb0e83d34 / -— |
| Jogador 4 | 3-7 | 54 | PASS | UNKNOWN | 59.0 | 5 | 97 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 55 | SELL | UNKNOWN | 59.0 | 5 | 107 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -eab06dbd-05d4-43b6-88f0-e6abb0e83d34 |
| Jogador 4 | 4-1 | 56 | SELL | UNKNOWN | 59.0 | 5 | 109 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5e247068-fe03-467e-9e7d-ab85ade7fdae |
| Jogador 4 | 4-1 | 57 | PASS | UNKNOWN | 59.0 | 5 | 112 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 58 | BUY | UNKNOWN | 48.0 | 6 | 123 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4363594b-375b-45d4-9b1a-0c1ab96367a1 / -— |
| Jogador 4 | 4-2 | 59 | BUY | UNKNOWN | 48.0 | 6 | 121 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +090f2ba6-5514-49ba-a80d-a0711cd06245 / -— |
| Jogador 4 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 118 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002202142495661974 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 61 | BUY | UNKNOWN | 36.0 | 6 | 129 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +7bcf9a7f-a7c9-44a7-9d12-e1ba998b23ed / -— |
| Jogador 4 | 4-3 | 62 | BUY | UNKNOWN | 36.0 | 6 | 126 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +7b3e8122-3b51-46b5-94a8-68fb77156e0e / -— |
| Jogador 4 | 4-3 | 63 | PASS | UNKNOWN | 36.0 | 6 | 123 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.675100326538086 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 64 | BUY | UNKNOWN | 25.0 | 6 | 134 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005070713348686695 | 0.0 | 0.0 | +29a44465-8a09-49e7-abfc-a27e987543f1 / -— |
| Jogador 4 | 4-4 | 65 | BUY | UNKNOWN | 25.0 | 6 | 132 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012742347083985806 | 0.0 | 0.0 | +b5b3098f-d48c-42b8-8022-639a25225980 / -29a44465-8a09-49e7-abfc-a27e987543f1,4363594b-375b-45d4-9b1a-0c1ab96367a1 |
| Jogador 4 | 4-4 | 66 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 130 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -9.644662350183353e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 67 | BUY | UNKNOWN | 25.0 | 6 | 141 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3a1de7b3-af72-4024-8105-588fa4ec946b / -— |
| Jogador 4 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 138 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010706636123359203 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 69 | PASS | UNKNOWN | 25.0 | 6 | 138 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 70 | SELL | UNKNOWN | 25.0 | 6 | 149 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -838eb81f-88a4-41a2-b2e5-7d6784d86773 |
| Jogador 4 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 150 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0008168427157215774 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 72 | PASS | UNKNOWN | 25.0 | 6 | 150 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 73 | SELL | UNKNOWN | 25.0 | 6 | 160 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0037499999161809683 | 0.0 | 0.0 | +— / -b5b3098f-d48c-42b8-8022-639a25225980 |
| Jogador 4 | 4-7 | 74 | PASS | UNKNOWN | 25.0 | 6 | 165 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 75 | SELL | UNKNOWN | 25.0 | 6 | 175 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7b3e8122-3b51-46b5-94a8-68fb77156e0e |
| Jogador 4 | 5-1 | 76 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 178 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.02164674922823906 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 77 | PASS | UNKNOWN | 25.0 | 6 | 178 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 78 | SELL | UNKNOWN | 10.0 | 6 | 188 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3a1de7b3-af72-4024-8105-588fa4ec946b |
| Jogador 4 | 5-2 | 79 | MOVE_BENCH | UNKNOWN | 10.0 | 6 | 191 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008590586483478546 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 80 | PASS | UNKNOWN | 10.0 | 6 | 191 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.799999952316284 | -0.1428571492433548 | +— / -090f2ba6-5514-49ba-a80d-a0711cd06245,0b62545c-1de0-47d8-bb4c-119f7e1526b3,31aa0a5f-4d66-48c2-b6d4-b76ac220c752,421bcbcb-ecb2-4af8-88d4-7be6cd284d27,4e00fb2f-75c1-4580-bd09-cb73c31af01f,7bcf9a7f-a7c9-44a7-9d12-e1ba998b23ed,95829f2e-ad17-448d-a385-fdcf81872dc8,9614eae9-6f31-48db-a3be-9b4b2c5034c8,a19fc47b-fc81-49b2-bc25-d25d58b8deef,b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.023252759128808975 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00010927611583610997 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010485479142516851 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4a7ac9c5-c110-4566-80e5-25d9e6033799 / -— |
| Jogador 5 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00290195201523602 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0005286530940793455 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015336422249674797 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df330dae-9fc1-440f-896d-a733d052e5ba / -— |
| Jogador 5 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000986928353086114 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 15 | PASS | UNKNOWN | 100.0 | 4 | 2 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 16 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0debca82-3a2a-44ba-af48-83211d5e5243 / -— |
| Jogador 5 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 4 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 18 | PASS | UNKNOWN | 94.0 | 4 | 4 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 19 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 10 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 21 | PASS | UNKNOWN | 89.0 | 4 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3215126991271973 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 22 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 17 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 17 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 24 | PASS | UNKNOWN | 84.0 | 4 | 17 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007463658112101257 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 24 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014835124835371971 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 27 | PASS | UNKNOWN | 84.0 | 4 | 24 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4799489974975586 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 28 | BUY | UNKNOWN | 78.0 | 5 | 32 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008454401977360249 | 0.0 | 0.0 | +ae570779-3ae8-49b3-acdb-607fc512fcea / -— |
| Jogador 5 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 78.0 | 5 | 30 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010840937029570341 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 30 | PASS | UNKNOWN | 78.0 | 5 | 30 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 31 | BUY | UNKNOWN | 72.0 | 5 | 40 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +c5593e47-f48a-4362-b230-dfa3d7d36ec9 / -— |
| Jogador 5 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 39 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012921289540827274 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 33 | PASS | UNKNOWN | 72.0 | 5 | 39 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 34 | BUY | UNKNOWN | 72.0 | 5 | 49 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +79ed9815-7667-4e50-86a3-420599ce8c79 / -— |
| Jogador 5 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 47 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 2.2567481209989637e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 36 | PASS | UNKNOWN | 72.0 | 5 | 47 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 37 | BUY | UNKNOWN | 62.0 | 5 | 59 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +35a674f6-a230-480b-a93f-f7ec76d78658 / -— |
| Jogador 5 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 62.0 | 5 | 57 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00020879620569758117 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 39 | PASS | UNKNOWN | 62.0 | 5 | 57 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 40 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 70 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0001862288045231253 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 70 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 2.2567481209989637e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 42 | PASS | UNKNOWN | 52.0 | 5 | 70 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7162978649139404 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 43 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 81 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00020879620569758117 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 81 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0001862288045231253 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 45 | PASS | UNKNOWN | 52.0 | 5 | 81 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 46 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 91 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0036996551789343357 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 91 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01223788969218731 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 48 | PASS | UNKNOWN | 52.0 | 5 | 91 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8251004219055176 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 49 | SELL | UNKNOWN | 41.0 | 5 | 101 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c5593e47-f48a-4362-b230-dfa3d7d36ec9 |
| Jogador 5 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 41.0 | 5 | 102 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00022974239254835993 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 51 | PASS | UNKNOWN | 41.0 | 5 | 102 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 52 | SELL | UNKNOWN | 31.0 | 5 | 113 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -35a674f6-a230-480b-a93f-f7ec76d78658 |
| Jogador 5 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 31.0 | 5 | 115 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012011525221168995 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 54 | PASS | UNKNOWN | 31.0 | 5 | 115 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 55 | SELL | UNKNOWN | 31.0 | 5 | 126 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4a7ac9c5-c110-4566-80e5-25d9e6033799 |
| Jogador 5 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 31.0 | 5 | 128 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01355888694524765 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 57 | PASS | UNKNOWN | 31.0 | 5 | 128 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7640366554260254 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 58 | BUY | UNKNOWN | 19.0 | 6 | 139 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d9fdb961-a3e3-4e39-9970-e46ffd59fc3b / -— |
| Jogador 5 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 135 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00023911958851385862 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 135 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0029969285242259502 | -2.7640366554260254 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 61 | BUY | UNKNOWN | 7.0 | 6 | 146 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +72c247af-bdc3-410c-98dd-dd72b56f2818 / -— |
| Jogador 5 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 143 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011704990640282631 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 63 | PASS | UNKNOWN | 7.0 | 6 | 143 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7996766567230225 | -1.0 | +— / -0debca82-3a2a-44ba-af48-83211d5e5243,4c71fb0c-00db-4e1e-8563-2ca901248b7f,72c247af-bdc3-410c-98dd-dd72b56f2818,79ed9815-7667-4e50-86a3-420599ce8c79,ae570779-3ae8-49b3-acdb-607fc512fcea,d9fdb961-a3e3-4e39-9970-e46ffd59fc3b,df330dae-9fc1-440f-896d-a733d052e5ba,df7d3860-9b2e-45ed-b564-281d95e64e82,f9c418e0-f8aa-4492-8b97-8855ce3af370 |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.006626097485423088 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00013693237269762903 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008312314748764038 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f29b0444-8dd6-44a6-9a04-824febf737a0 / -— |
| Jogador 6 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002930943388491869 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c19cf6a8-c66e-4670-b0fc-fb83453f22e7 / -— |
| Jogador 6 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019072314724326134 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +75005e9c-56d1-48d6-815e-573e489e3dd7 / -— |
| Jogador 6 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006832475773990154 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007438803091645241 | 2.7370495796203613 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +43da0d73-facd-488b-b856-94e9496a97f9 / -— |
| Jogador 6 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000860844214912504 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 18 | PASS | UNKNOWN | 100.0 | 4 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.612117052078247 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 / -— |
| Jogador 6 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007863485254347324 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 21 | PASS | UNKNOWN | 100.0 | 4 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 22 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.014695852994918823 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010677498066797853 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 24 | PASS | UNKNOWN | 100.0 | 4 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 25 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015195087529718876 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 25 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00645276065915823 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 27 | PASS | UNKNOWN | 100.0 | 4 | 25 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7370495796203613 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 28 | BUY | UNKNOWN | 100.0 | 5 | 34 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +53bbd605-d60b-4555-b5e8-29f1cfbb83b4 / -— |
| Jogador 6 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 32 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0014608781784772873 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 30 | PASS | UNKNOWN | 100.0 | 5 | 32 | 3 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 43 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008104134351015091 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 43 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0067076063714921474 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 33 | PASS | UNKNOWN | 100.0 | 5 | 43 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 34 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 54 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 54 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004992123693227768 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 36 | PASS | UNKNOWN | 100.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7662978172302246 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 68 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010530976578593254 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 68 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 39 | PASS | UNKNOWN | 100.0 | 5 | 68 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 40 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 82 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008530976250767708 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 82 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00899212434887886 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 42 | PASS | UNKNOWN | 100.0 | 5 | 82 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0504989624023438 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 43 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004992123693227768 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 45 | PASS | UNKNOWN | 100.0 | 5 | 96 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 46 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0125309769064188 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 109 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 48 | PASS | UNKNOWN | 100.0 | 5 | 109 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0004990100860596 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 49 | SELL | UNKNOWN | 100.0 | 5 | 123 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c19cf6a8-c66e-4670-b0fc-fb83453f22e7 |
| Jogador 6 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 125 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010530976578593254 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 51 | PASS | UNKNOWN | 100.0 | 5 | 125 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 52 | SELL | UNKNOWN | 100.0 | 5 | 139 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 |
| Jogador 6 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 141 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00899212434887886 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 54 | PASS | UNKNOWN | 100.0 | 5 | 141 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 55 | SELL | UNKNOWN | 100.0 | 5 | 154 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 |
| Jogador 6 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 156 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0027062930166721344 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 57 | PASS | UNKNOWN | 100.0 | 5 | 156 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0336546897888184 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 58 | BUY | UNKNOWN | 100.0 | 6 | 170 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7fd8b302-97aa-4373-94f4-adfcad477ed2 / -— |
| Jogador 6 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 167 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01641383022069931 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 167 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006420550402253866 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 61 | BUY | UNKNOWN | 100.0 | 6 | 181 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +03e5f6e4-e80d-49c1-b5bb-e5b158d96f51 / -— |
| Jogador 6 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 177 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002223644405603409 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 63 | PASS | UNKNOWN | 100.0 | 6 | 177 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 64 | BUY | UNKNOWN | 100.0 | 6 | 191 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +e4764e13-e26d-4358-980a-c7c625e26726 / -— |
| Jogador 6 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 188 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00021499660215340555 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 66 | PASS | UNKNOWN | 100.0 | 6 | 188 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 67 | BUY | UNKNOWN | 100.0 | 6 | 201 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +226f36b1-cb9a-464a-a10a-3f21ebd41f24 / -— |
| Jogador 6 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 199 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005213828757405281 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 69 | PASS | UNKNOWN | 100.0 | 6 | 199 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 70 | BUY | UNKNOWN | 100.0 | 6 | 213 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +cba152f4-af54-4d82-a35d-67aa165174be / -— |
| Jogador 6 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 210 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 72 | PASS | UNKNOWN | 100.0 | 6 | 210 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9617230892181396 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 73 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 224 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.006490749306976795 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 74 | PASS | UNKNOWN | 100.0 | 6 | 224 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 75 | SELL | UNKNOWN | 100.0 | 6 | 237 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -226f36b1-cb9a-464a-a10a-3f21ebd41f24 |
| Jogador 6 | 5-1 | 76 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 239 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017435415647923946 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 77 | PASS | UNKNOWN | 100.0 | 6 | 239 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 78 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 253 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0015665726969018579 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 79 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 253 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022564586251974106 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 80 | PASS | UNKNOWN | 100.0 | 6 | 253 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.121668577194214 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 81 | SELL | UNKNOWN | 100.0 | 6 | 267 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -f29b0444-8dd6-44a6-9a04-824febf737a0 |
| Jogador 6 | 5-3 | 82 | EQUIP_FROM_INVENTORY | UNKNOWN | 100.0 | 6 | 269 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.00047097483184188604 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 83 | PASS | UNKNOWN | 100.0 | 6 | 269 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 84 | SELL | UNKNOWN | 100.0 | 6 | 283 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7fd8b302-97aa-4373-94f4-adfcad477ed2 |
| Jogador 6 | 5-4 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 286 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0021868636831641197 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 86 | PASS | UNKNOWN | 100.0 | 6 | 286 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 87 | SELL | UNKNOWN | 100.0 | 6 | 299 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -cba152f4-af54-4d82-a35d-67aa165174be |
| Jogador 6 | 5-5 | 88 | EQUIP_FROM_INVENTORY | UNKNOWN | 100.0 | 6 | 302 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0068862661719322205 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 89 | PASS | UNKNOWN | 100.0 | 6 | 302 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 90 | EQUIP_FROM_INVENTORY | UNKNOWN | 100.0 | 6 | 316 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.003366216318681836 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 91 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 316 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0024457075633108616 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 92 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 316 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.003241077298298478 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 93 | PASS | UNKNOWN | 100.0 | 6 | 316 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7496767044067383 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 94 | BUY | UNKNOWN | 87.0 | 6 | 326 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +91eb044c-6989-4b6a-a9fa-a59f75b56743 / -— |
| Jogador 6 | 5-7 | 95 | SELL | UNKNOWN | 87.0 | 6 | 323 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -91eb044c-6989-4b6a-a9fa-a59f75b56743 |
| Jogador 6 | 5-7 | 96 | PASS | UNKNOWN | 87.0 | 6 | 326 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 97 | EQUIP_FROM_INVENTORY | UNKNOWN | 87.0 | 6 | 336 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.007087084464728832 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 6 | 336 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0019114402821287513 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 99 | BUY | UNKNOWN | 87.0 | 6 | 336 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +674bcfdb-fddd-498c-ba65-ef3a3b989f07 / -— |
| Jogador 6 | 6-1 | 100 | PASS | UNKNOWN | 87.0 | 6 | 333 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 101 | SELL | UNKNOWN | 71.0 | 6 | 344 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -674bcfdb-fddd-498c-ba65-ef3a3b989f07 |
| Jogador 6 | 6-2 | 102 | BUY | UNKNOWN | 71.0 | 6 | 347 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +54574f38-262f-44ac-83da-03088b8bdea3 / -— |
| Jogador 6 | 6-2 | 103 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 344 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017291723052039742 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 104 | PASS | UNKNOWN | 71.0 | 6 | 344 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 105 | SELL | UNKNOWN | 71.0 | 6 | 355 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -03e5f6e4-e80d-49c1-b5bb-e5b158d96f51 |
| Jogador 6 | 6-3 | 106 | EQUIP_FROM_INVENTORY | UNKNOWN | 71.0 | 6 | 359 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.00037502357736229897 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 107 | EQUIP_FROM_INVENTORY | UNKNOWN | 71.0 | 6 | 359 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.003411323530599475 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 108 | PASS | UNKNOWN | 71.0 | 6 | 359 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 109 | EQUIP_FROM_INVENTORY | UNKNOWN | 54.0 | 6 | 370 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007087084464728832 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 110 | BUY | UNKNOWN | 54.0 | 6 | 370 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +bdee5671-864a-47c9-9576-9e0d8d2a7c6a / -— |
| Jogador 6 | 6-4 | 111 | MOVE_BENCH | UNKNOWN | 54.0 | 6 | 367 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019987374544143677 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 112 | PASS | UNKNOWN | 54.0 | 6 | 367 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 113 | SELL | UNKNOWN | 54.0 | 6 | 378 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -54574f38-262f-44ac-83da-03088b8bdea3 |
| Jogador 6 | 6-5 | 114 | EQUIP_FROM_INVENTORY | UNKNOWN | 54.0 | 6 | 381 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.00037502357736229897 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 115 | PASS | UNKNOWN | 54.0 | 6 | 381 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 116 | BUY | UNKNOWN | 54.0 | 7 | 392 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2b10436d-ccfe-4329-aef8-2769899b3787 / -— |
| Jogador 6 | 6-6 | 117 | MOVE_BENCH | UNKNOWN | 54.0 | 7 | 387 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0005396801861934364 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 118 | MOVE_BENCH | UNKNOWN | 54.0 | 7 | 387 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.0008551867213100195 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 119 | PASS | UNKNOWN | 54.0 | 7 | 387 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | -2.799999952316284 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 120 | EQUIP_FROM_INVENTORY | UNKNOWN | 39.0 | 7 | 398 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.003411323530599475 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 121 | EQUIP_FROM_INVENTORY | UNKNOWN | 39.0 | 7 | 398 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007088176906108856 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 122 | BUY | UNKNOWN | 39.0 | 7 | 398 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +46b04fe4-ef4d-4449-94d0-d8bc9660c4e0 / -— |
| Jogador 6 | 6-7 | 123 | PASS | UNKNOWN | 39.0 | 7 | 395 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 124 | BUY | UNKNOWN | 39.0 | 7 | 406 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +ffd44f6f-388e-4792-ae4f-77f2faa3e95f / -— |
| Jogador 6 | 7-1 | 125 | EQUIP_FROM_INVENTORY | UNKNOWN | 39.0 | 7 | 403 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007267523556947708 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 126 | PASS | UNKNOWN | 39.0 | 7 | 403 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.2336747646331787 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 127 | BUY | UNKNOWN | 39.0 | 7 | 414 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +497fbcb9-9d15-43f0-ad71-96eeceeee99d / -— |
| Jogador 6 | 7-2 | 128 | MOVE_BENCH | UNKNOWN | 39.0 | 7 | 410 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01723688654601574 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 129 | MOVE_BENCH | UNKNOWN | 39.0 | 7 | 410 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0004396617878228426 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 130 | PASS | UNKNOWN | 39.0 | 7 | 410 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 131 | BUY | UNKNOWN | 16.0 | 7 | 420 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6875f839-cf68-443f-9776-887087b375d3 / -— |
| Jogador 6 | 7-3 | 132 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 416 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019083894789218903 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 133 | MOVE_BENCH | UNKNOWN | 16.0 | 7 | 416 | 5 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0001745454064803198 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 134 | PASS | UNKNOWN | 16.0 | 7 | 416 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.9000000953674316 | 0.7142857313156128 | +— / -2b10436d-ccfe-4329-aef8-2769899b3787,43da0d73-facd-488b-b856-94e9496a97f9,46b04fe4-ef4d-4449-94d0-d8bc9660c4e0,497fbcb9-9d15-43f0-ad71-96eeceeee99d,53bbd605-d60b-4555-b5e8-29f1cfbb83b4,6875f839-cf68-443f-9776-887087b375d3,698cc451-66f5-4a58-901b-20de596311c9,75005e9c-56d1-48d6-815e-573e489e3dd7,bdee5671-864a-47c9-9576-9e0d8d2a7c6a,e4764e13-e26d-4358-980a-c7c625e26726,ffd44f6f-388e-4792-ae4f-77f2faa3e95f |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.00916248094290495 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0025833987165242434 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0035138402599841356 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 5.808613423141651e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009403880685567856 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d4c65b41-a22a-4d60-8a70-547d539e4903 / -— |
| Jogador 7 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011759456247091293 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +de82e676-8d8b-4437-958e-a8398a3cfade / -— |
| Jogador 7 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0047717951238155365 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002611472737044096 | -2.4799489974975586 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 16 | BUY | UNKNOWN | 94.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +0cf5c315-d2f3-4854-a95b-07912b83ea81 / -— |
| Jogador 7 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00879499688744545 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 18 | PASS | UNKNOWN | 94.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 19 | BUY | UNKNOWN | 88.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3ffefe44-52ff-4118-83fb-ae8237b6caa0 / -— |
| Jogador 7 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 21 | PASS | UNKNOWN | 88.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 22 | BUY | UNKNOWN | 83.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +fb7c0635-9f86-4c1e-b354-37372f84d656 / -— |
| Jogador 7 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 83.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003452996024861932 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 24 | PASS | UNKNOWN | 83.0 | 4 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 25 | BUY | UNKNOWN | 83.0 | 4 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +599caeca-96ef-4308-b6cd-f65b005879e2 / -— |
| Jogador 7 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 83.0 | 4 | 19 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012275861576199532 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 27 | PASS | UNKNOWN | 83.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 28 | BUY | UNKNOWN | 77.0 | 5 | 26 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6c691ca5-c042-46de-8d64-493514f2d793 / -— |
| Jogador 7 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005258398130536079 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 30 | PASS | UNKNOWN | 77.0 | 5 | 23 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 31 | BUY | UNKNOWN | 77.0 | 5 | 31 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +584991bb-37b3-4ac1-8e29-14e0d74c5e78 / -— |
| Jogador 7 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 28 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00022944321972317994 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 33 | PASS | UNKNOWN | 77.0 | 5 | 28 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 34 | BUY | UNKNOWN | 77.0 | 5 | 35 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ad1693cd-1ab5-43a9-8164-25929b8bd68e / -— |
| Jogador 7 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 33 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005587168037891388 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 36 | PASS | UNKNOWN | 77.0 | 5 | 33 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.76159405708313 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 43 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011159656569361687 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 43 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00021655939053744078 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 39 | PASS | UNKNOWN | 77.0 | 5 | 43 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 40 | SELL | UNKNOWN | 67.0 | 5 | 52 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -42edb83f-b613-45e2-95e2-d603ddf9d104 |
| Jogador 7 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 54 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010563507676124573 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 42 | PASS | UNKNOWN | 67.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7162978649139404 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 43 | SELL | UNKNOWN | 67.0 | 5 | 65 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d4c65b41-a22a-4d60-8a70-547d539e4903 |
| Jogador 7 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 66 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005155072081834078 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 45 | PASS | UNKNOWN | 67.0 | 5 | 66 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 46 | SELL | UNKNOWN | 67.0 | 5 | 76 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -599caeca-96ef-4308-b6cd-f65b005879e2 |
| Jogador 7 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 78 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00622017215937376 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 48 | PASS | UNKNOWN | 67.0 | 5 | 78 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 49 | SELL | UNKNOWN | 57.0 | 5 | 88 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -de82e676-8d8b-4437-958e-a8398a3cfade |
| Jogador 7 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 90 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005161771085113287 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 51 | PASS | UNKNOWN | 57.0 | 5 | 90 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 52 | SELL | UNKNOWN | 47.0 | 5 | 101 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ad1693cd-1ab5-43a9-8164-25929b8bd68e |
| Jogador 7 | 3-7 | 53 | SELL | UNKNOWN | 47.0 | 5 | 103 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3ffefe44-52ff-4118-83fb-ae8237b6caa0 |
| Jogador 7 | 3-7 | 54 | PASS | UNKNOWN | 47.0 | 5 | 106 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 55 | SELL | UNKNOWN | 47.0 | 5 | 117 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6c691ca5-c042-46de-8d64-493514f2d793 |
| Jogador 7 | 4-1 | 56 | BUY | UNKNOWN | 47.0 | 5 | 120 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +97d52b06-365b-44ad-b4f9-63e0f9503c8a / -— |
| Jogador 7 | 4-1 | 57 | PASS | UNKNOWN | 47.0 | 5 | 118 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 58 | BUY | UNKNOWN | 47.0 | 6 | 129 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0803068a-0141-4e75-ab81-12bb13986025 / -— |
| Jogador 7 | 4-2 | 59 | BUY | UNKNOWN | 47.0 | 6 | 127 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7920bf77-c0ba-4906-a82d-6c18bc42f4d9 / -— |
| Jogador 7 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 125 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006928954389877617 | -2.6251003742218018 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 61 | BUY | UNKNOWN | 36.0 | 6 | 135 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +80c51b33-0a85-4f21-a797-9551aa10760f / -— |
| Jogador 7 | 4-3 | 62 | BUY | UNKNOWN | 36.0 | 6 | 131 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008318805135786533 | 0.0 | 0.0 | +c7841e00-91da-410b-b00f-62f4bf32f666 / -— |
| Jogador 7 | 4-3 | 63 | PASS | UNKNOWN | 36.0 | 6 | 128 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8836545944213867 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 64 | BUY | UNKNOWN | 36.0 | 6 | 139 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005255024880170822 | 0.0 | 0.0 | +5b6dec85-6970-4575-b364-21c3123995a5 / -— |
| Jogador 7 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 36.0 | 6 | 136 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 66 | PASS | UNKNOWN | 36.0 | 6 | 136 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 67 | BUY | UNKNOWN | 36.0 | 6 | 146 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b1efce8c-0cb0-47fc-a361-c50a76c0f9de / -— |
| Jogador 7 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 36.0 | 6 | 144 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00044883694499731064 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 69 | PASS | UNKNOWN | 36.0 | 6 | 144 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 70 | SELL | UNKNOWN | 24.0 | 6 | 154 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0803068a-0141-4e75-ab81-12bb13986025 |
| Jogador 7 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 156 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00044883694499731064 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 72 | PASS | UNKNOWN | 24.0 | 6 | 156 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 73 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 167 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 74 | PASS | UNKNOWN | 24.0 | 6 | 167 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 75 | SELL | UNKNOWN | 24.0 | 6 | 177 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7920bf77-c0ba-4906-a82d-6c18bc42f4d9 |
| Jogador 7 | 5-1 | 76 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 179 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00046643815585412085 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 77 | PASS | UNKNOWN | 24.0 | 6 | 179 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 78 | SELL | UNKNOWN | 24.0 | 6 | 191 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -97d52b06-365b-44ad-b4f9-63e0f9503c8a |
| Jogador 7 | 5-2 | 79 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 193 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0029364582151174545 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 80 | PASS | UNKNOWN | 24.0 | 6 | 193 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 81 | SELL | UNKNOWN | 24.0 | 6 | 205 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b1efce8c-0cb0-47fc-a361-c50a76c0f9de |
| Jogador 7 | 5-3 | 82 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 207 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 83 | PASS | UNKNOWN | 24.0 | 6 | 207 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.799999952316284 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 84 | SELL | UNKNOWN | 9.0 | 6 | 217 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0024999999441206455 | 0.0 | 0.0 | +— / -5b6dec85-6970-4575-b364-21c3123995a5 |
| Jogador 7 | 5-4 | 85 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 220 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010635419748723507 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 86 | PASS | UNKNOWN | 9.0 | 6 | 220 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 87 | SELL | UNKNOWN | 9.0 | 6 | 230 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -80c51b33-0a85-4f21-a797-9551aa10760f |
| Jogador 7 | 5-5 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 9.0 | 6 | 234 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0013117119669914246 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 89 | PASS | UNKNOWN | 9.0 | 6 | 234 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 90 | BUY | UNKNOWN | 9.0 | 6 | 245 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f6000a82-1241-4220-9362-c8d788472db0 / -— |
| Jogador 7 | 5-6 | 91 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 242 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007007436943240464 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 92 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 242 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 93 | PASS | UNKNOWN | 9.0 | 6 | 242 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 94 | SELL | UNKNOWN | 9.0 | 6 | 252 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -584991bb-37b3-4ac1-8e29-14e0d74c5e78 |
| Jogador 7 | 5-7 | 95 | CRAFT_AND_EQUIP | UNKNOWN | 9.0 | 6 | 255 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008091371273621917 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 96 | PASS | UNKNOWN | 9.0 | 6 | 255 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 97 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 6 | 265 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.002801489783450961 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 9.0 | 6 | 265 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.00026744394563138485 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 99 | CRAFT_AND_EQUIP | UNKNOWN | 9.0 | 6 | 265 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0016543474048376083 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 100 | PASS | UNKNOWN | 9.0 | 6 | 265 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 101 | PASS | UNKNOWN | 9.0 | 6 | 275 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 102 | PASS | UNKNOWN | 9.0 | 6 | 275 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 103 | PASS | UNKNOWN | 9.0 | 6 | 275 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 104 | PASS | UNKNOWN | 9.0 | 6 | 275 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.135409116744995 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 105 | PASS | UNKNOWN | 9.0 | 6 | 287 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006579839624464512 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 106 | PASS | UNKNOWN | 9.0 | 6 | 287 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 107 | PASS | UNKNOWN | 9.0 | 6 | 287 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 108 | PASS | UNKNOWN | 9.0 | 6 | 287 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.085409164428711 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 109 | PASS | UNKNOWN | 9.0 | 6 | 299 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006548538338392973 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 110 | PASS | UNKNOWN | 9.0 | 6 | 299 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 111 | PASS | UNKNOWN | 9.0 | 6 | 299 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 112 | PASS | UNKNOWN | 9.0 | 6 | 299 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 113 | PASS | UNKNOWN | 9.0 | 6 | 310 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006548538338392973 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 114 | PASS | UNKNOWN | 9.0 | 6 | 310 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 115 | PASS | UNKNOWN | 9.0 | 6 | 310 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.135409116744995 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 116 | BUY | UNKNOWN | 9.0 | 7 | 322 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +425a58b3-d906-4381-9afc-00f9852c9982 / -— |
| Jogador 7 | 6-6 | 117 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 319 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0043882885947823524 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 118 | BUY | UNKNOWN | 9.0 | 7 | 319 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ae9da355-52b7-402c-be6e-41fa1148a550 / -— |
| Jogador 7 | 6-6 | 119 | PASS | UNKNOWN | 9.0 | 7 | 316 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 120 | BUY | UNKNOWN | 9.0 | 7 | 327 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d47034a1-8b51-4b82-b1b4-5f2aee8f959a / -— |
| Jogador 7 | 6-7 | 121 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 324 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007581343874335289 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 122 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 324 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010820365510880947 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 123 | PASS | UNKNOWN | 9.0 | 7 | 324 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 124 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 7 | 335 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0035788787063211203 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 125 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 335 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -8.817537811012244e-09 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 126 | PASS | UNKNOWN | 9.0 | 7 | 335 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 127 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 346 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011210577562451363 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 128 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 346 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007855905219912529 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 129 | PASS | UNKNOWN | 9.0 | 7 | 346 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 130 | PASS | UNKNOWN | 9.0 | 7 | 346 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.130096435546875 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 131 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 359 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006000003311783075 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 132 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 359 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00785590149462223 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 133 | MOVE_BENCH | UNKNOWN | 9.0 | 7 | 359 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011210577562451363 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 134 | PASS | UNKNOWN | 9.0 | 7 | 359 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.1257431507110596 | 1.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.025681883096694946 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +64afe66e-d5a9-466c-a4ff-9d32c9f153ce / -— |
| Jogador 8 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.026841219514608383 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008705860003829002 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a349fd40-8d8c-4de8-9ff0-b3263fd120bc / -— |
| Jogador 8 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015570320188999176 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005479427520185709 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +64f24363-3325-4538-972e-a6d8260b3787 / -— |
| Jogador 8 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -5.621658419840969e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 12 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a524fad3-c7d3-4fa7-9c62-1803c8e7c865 / -— |
| Jogador 8 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.021103236824274063 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009278557845391333 | 2.637049674987793 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +4b4cc4ba-04a0-4e04-88f2-e6913a342285 / -— |
| Jogador 8 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014619294553995132 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 18 | PASS | UNKNOWN | 100.0 | 4 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 17 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +b280845c-ba0a-4ef6-95ae-eae11f4882a1 / -— |
| Jogador 8 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0026148930191993713 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 21 | PASS | UNKNOWN | 100.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 22 | BUY | UNKNOWN | 95.0 | 4 | 20 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +7915a339-3bda-4275-80ae-9941370ea609 / -— |
| Jogador 8 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017415062757208943 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 24 | PASS | UNKNOWN | 95.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 25 | BUY | UNKNOWN | 95.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2e656a3d-eed0-40bb-a831-443d972d6588 / -— |
| Jogador 8 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 20 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004797293338924646 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 27 | PASS | UNKNOWN | 95.0 | 4 | 20 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 28 | BUY | UNKNOWN | 95.0 | 5 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6a3fff4b-0ae4-4f8f-b64e-c55868db57b2 / -— |
| Jogador 8 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018022794974967837 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 30 | PASS | UNKNOWN | 95.0 | 5 | 25 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 31 | BUY | UNKNOWN | 90.0 | 5 | 32 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +57903c42-49ca-43e1-8f86-42429c189fb5 / -— |
| Jogador 8 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 29 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.014241838827729225 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 33 | PASS | UNKNOWN | 90.0 | 5 | 29 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 34 | BUY | UNKNOWN | 90.0 | 5 | 36 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4d995451-2e5c-43c2-93f0-22e074e35ab2 / -— |
| Jogador 8 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 32 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000640711048617959 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 36 | PASS | UNKNOWN | 90.0 | 5 | 32 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 37 | BUY | UNKNOWN | 90.0 | 5 | 41 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +4ac49c80-f0c3-47ae-a031-96928d244e13 / -— |
| Jogador 8 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 37 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01521181222051382 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 39 | PASS | UNKNOWN | 90.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5827829837799072 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 40 | BUY | UNKNOWN | 80.0 | 5 | 45 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008383546024560928 | 0.0 | 0.0 | +e4605ac7-0b51-4f1c-a658-f7d25f9a9dae / -— |
| Jogador 8 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 42 | 4 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009032691013999283 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 42 | PASS | UNKNOWN | 80.0 | 5 | 42 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5370495319366455 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 43 | SELL | UNKNOWN | 71.0 | 5 | 52 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -a349fd40-8d8c-4de8-9ff0-b3263fd120bc |
| Jogador 8 | 3-4 | 44 | SELL | UNKNOWN | 71.0 | 5 | 53 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b280845c-ba0a-4ef6-95ae-eae11f4882a1 |
| Jogador 8 | 3-4 | 45 | PASS | UNKNOWN | 71.0 | 5 | 56 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 46 | SELL | UNKNOWN | 71.0 | 5 | 67 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -57903c42-49ca-43e1-8f86-42429c189fb5 |
| Jogador 8 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 71.0 | 5 | 70 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016181570244953036 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 48 | PASS | UNKNOWN | 71.0 | 5 | 70 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 49 | SELL | UNKNOWN | 61.0 | 5 | 81 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -64f24363-3325-4538-972e-a6d8260b3787 |
| Jogador 8 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 61.0 | 5 | 82 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00024444281007163227 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 51 | PASS | UNKNOWN | 61.0 | 5 | 82 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 52 | SELL | UNKNOWN | 61.0 | 5 | 93 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6a3fff4b-0ae4-4f8f-b64e-c55868db57b2 |
| Jogador 8 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 61.0 | 5 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0008008580771274865 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 54 | PASS | UNKNOWN | 61.0 | 5 | 96 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 55 | SELL | UNKNOWN | 61.0 | 5 | 106 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a524fad3-c7d3-4fa7-9c62-1803c8e7c865 |
| Jogador 8 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 61.0 | 5 | 108 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 57 | PASS | UNKNOWN | 61.0 | 5 | 108 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.933654546737671 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 58 | BUY | UNKNOWN | 61.0 | 6 | 120 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +08a36d54-bb5c-48a6-afb1-e0f9943bf069 / -— |
| Jogador 8 | 4-2 | 59 | BUY | UNKNOWN | 61.0 | 6 | 116 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +dfeacd3b-22c2-4ca5-a90e-c87b79d58ce7 / -— |
| Jogador 8 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | 61.0 | 6 | 113 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019717570394277573 | 2.8004989624023438 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 61 | BUY | UNKNOWN | 61.0 | 6 | 125 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1fa69553-5270-4459-986b-600f748711b7 / -— |
| Jogador 8 | 4-3 | 62 | BUY | UNKNOWN | 61.0 | 6 | 122 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8455b875-27e0-4172-9311-5cbb3e2242b9 / -— |
| Jogador 8 | 4-3 | 63 | PASS | UNKNOWN | 61.0 | 6 | 119 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.714036703109741 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 64 | BUY | UNKNOWN | 49.0 | 6 | 129 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +1f7f2a48-1318-4fc6-87cc-03d557bf69ea / -— |
| Jogador 8 | 4-4 | 65 | BUY | UNKNOWN | 49.0 | 6 | 126 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +17170204-1921-4cf1-b92b-cc73bb0701ea / -— |
| Jogador 8 | 4-4 | 66 | PASS | UNKNOWN | 49.0 | 6 | 124 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 67 | BUY | UNKNOWN | 49.0 | 6 | 134 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9cc98c55-1b3a-4b31-ae06-f66098e86e8f / -— |
| Jogador 8 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 132 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0057432581670582294 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 69 | PASS | UNKNOWN | 49.0 | 6 | 132 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 70 | SELL | UNKNOWN | 49.0 | 6 | 142 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -17170204-1921-4cf1-b92b-cc73bb0701ea |
| Jogador 8 | 4-6 | 71 | BUY | UNKNOWN | 49.0 | 6 | 144 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +241a8a03-6e6f-4a9a-8550-e9154f3e1e76 / -— |
| Jogador 8 | 4-6 | 72 | PASS | UNKNOWN | 49.0 | 6 | 141 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7996766567230225 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 73 | SELL | UNKNOWN | 36.0 | 6 | 152 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -9cc98c55-1b3a-4b31-ae06-f66098e86e8f |
| Jogador 8 | 4-7 | 74 | PASS | UNKNOWN | 36.0 | 6 | 154 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 75 | BUY | UNKNOWN | 36.0 | 6 | 165 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +5754c4b4-0a7d-49e5-93e4-b144c3090a41 / -— |
| Jogador 8 | 5-1 | 76 | SELL | UNKNOWN | 36.0 | 6 | 162 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -8455b875-27e0-4172-9311-5cbb3e2242b9 |
| Jogador 8 | 5-1 | 77 | PASS | UNKNOWN | 36.0 | 6 | 165 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.799999952316284 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 78 | BUY | UNKNOWN | 21.0 | 6 | 176 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +e270a6b1-23dd-49a0-8694-ba911eae4c71 / -— |
| Jogador 8 | 5-2 | 79 | SELL | UNKNOWN | 21.0 | 6 | 173 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -dfeacd3b-22c2-4ca5-a90e-c87b79d58ce7 |
| Jogador 8 | 5-2 | 80 | PASS | UNKNOWN | 21.0 | 6 | 176 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.950000047683716 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 81 | SELL | UNKNOWN | 5.0 | 6 | 187 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -1fa69553-5270-4459-986b-600f748711b7 |
| Jogador 8 | 5-3 | 82 | SELL | UNKNOWN | 5.0 | 6 | 190 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e270a6b1-23dd-49a0-8694-ba911eae4c71 |
| Jogador 8 | 5-3 | 83 | PASS | UNKNOWN | 5.0 | 6 | 193 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 84 | SELL | UNKNOWN | 5.0 | 6 | 204 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2e656a3d-eed0-40bb-a831-443d972d6588 |
| Jogador 8 | 5-4 | 85 | MOVE_BENCH | UNKNOWN | 5.0 | 6 | 207 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 86 | PASS | UNKNOWN | 5.0 | 6 | 207 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 87 | SELL | UNKNOWN | 5.0 | 6 | 217 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -241a8a03-6e6f-4a9a-8550-e9154f3e1e76 |
| Jogador 8 | 5-5 | 88 | SELL | UNKNOWN | 5.0 | 6 | 220 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5754c4b4-0a7d-49e5-93e4-b144c3090a41 |
| Jogador 8 | 5-5 | 89 | PASS | UNKNOWN | 5.0 | 6 | 223 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | 0.1428571492433548 | +— / -0832c739-e0cc-4b9d-9f18-a4dbfa570a02,08a36d54-bb5c-48a6-afb1-e0f9943bf069,1f7f2a48-1318-4fc6-87cc-03d557bf69ea,4ac49c80-f0c3-47ae-a031-96928d244e13,4b4cc4ba-04a0-4e04-88f2-e6913a342285,4d995451-2e5c-43c2-93f0-22e074e35ab2,64afe66e-d5a9-466c-a4ff-9d32c9f153ce,7915a339-3bda-4275-80ae-9941370ea609,e4605ac7-0b51-4f1c-a658-f7d25f9a9dae |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 48 | 37 | 18 | 2 | 0 | 0 | 0 | 0 | 179 | 32.0 |
- Jogador 1 — gasto por ação: BUY: 37g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 11g, stage 3: 9g, stage 4: 12g
| Jogador 2 | 86 | 56 | 33 | 1 | 0 | 0 | 0 | 0 | 355 | 34.0 |
- Jogador 2 — gasto por ação: BUY: 56g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 5g, stage 2: 16g, stage 3: 0g, stage 4: 13g, stage 5: 7g, stage 6: 12g, stage 7: 3g
| Jogador 3 | 53 | 52 | 28 | 2 | 0 | 0 | 0 | 0 | 188 | 24.0 |
- Jogador 3 — gasto por ação: BUY: 52g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 5g, stage 2: 23g, stage 3: 5g, stage 4: 19g, stage 5: 0g
| Jogador 4 | 53 | 54 | 29 | 3 | 0 | 0 | 0 | 0 | 191 | 26.0 |
- Jogador 4 — gasto por ação: BUY: 54g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 5g, stage 2: 17g, stage 3: 14g, stage 4: 18g, stage 5: 0g
| Jogador 5 | 42 | 26 | 5 | 1 | 0 | 0 | 0 | 0 | 143 | 30.0 |
- Jogador 5 — gasto por ação: BUY: 26g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 6g, stage 2: 9g, stage 3: 4g, stage 4: 7g
| Jogador 6 | 92 | 62 | 29 | 0 | 0 | 0 | 0 | 0 | 416 | 38.0 |
- Jogador 6 — gasto por ação: BUY: 62g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 6g, stage 2: 10g, stage 3: 0g, stage 4: 15g, stage 5: 3g, stage 6: 17g, stage 7: 11g
| Jogador 7 | 92 | 55 | 33 | 3 | 0 | 0 | 0 | 0 | 359 | 34.0 |
- Jogador 7 — gasto por ação: BUY: 55g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 19g, stage 3: 2g, stage 4: 18g, stage 5: 3g, stage 6: 9g, stage 7: 0g
| Jogador 8 | 59 | 63 | 38 | 4 | 0 | 0 | 0 | 0 | 223 | 30.0 |
- Jogador 8 — gasto por ação: BUY: 63g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 3g, stage 2: 20g, stage 3: 11g, stage 4: 23g, stage 5: 6g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 0 |
| Jogador 2 | 0 | 5 |
- Jogador 2 · 6-4 · step 109: PASS com 322g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-4 · step 110: PASS com 322g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-4 · step 111: PASS com 322g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-5 · step 113: PASS com 332g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-5 · step 114: PASS com 332g, HP 33, nível 6/8 (UNKNOWN).
| Jogador 3 | 0 | 0 |
| Jogador 4 | 0 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 0 | 0 |
| Jogador 7 | 0 | 12 |
- Jogador 7 · 6-2 · step 101: PASS com 275g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-2 · step 102: PASS com 275g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-2 · step 103: PASS com 275g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 105: PASS com 287g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 106: PASS com 287g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 107: PASS com 287g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 109: PASS com 299g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 110: PASS com 299g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 111: PASS com 299g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 113: PASS com 310g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 114: PASS com 310g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 7-2 · step 129: PASS com 346g, HP 9, nível 7/8 (UNKNOWN).
| Jogador 8 | 0 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 48 | 14 | 9 | 25 | 0.0083 | -0.3201 | 0.0022 | 0.3308 | 0.0060 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0075 (16 ações), CRAFT_AND_EQUIP: Δ 0.0000 (1 ações), EQUIP_FROM_INVENTORY: Δ 0.0333 (1 ações), MOVE_BENCH: Δ 0.0242 (20 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (9 ações)
| Jogador 2 | 86 | 21 | 19 | 46 | 0.0071 | -0.2287 | 0.0018 | 0.3573 | 0.0053 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0057 (21 ações), CRAFT_AND_EQUIP: Δ 0.0587 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0124 (35 ações), PASS: Δ -0.0137 (8 ações), SELL: Δ 0.0000 (13 ações)
| Jogador 3 | 53 | 16 | 19 | 18 | -0.0010 | -0.1467 | -0.0062 | 0.1410 | 0.0052 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0314 (21 ações), MOVE_BENCH: Δ 0.0162 (19 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0250 (12 ações)
| Jogador 4 | 53 | 11 | 11 | 31 | 0.0049 | -0.0525 | -0.0008 | 0.2318 | 0.0056 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0162 (23 ações), CRAFT_AND_EQUIP: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0356 (16 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0050 (12 ações)
| Jogador 5 | 42 | 14 | 17 | 11 | -0.0027 | -0.3455 | -0.0198 | 0.3380 | 0.0171 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0164 (11 ações), MOVE_BENCH: Δ 0.0002 (27 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0200 (3 ações)
| Jogador 6 | 92 | 24 | 19 | 49 | 0.0063 | -0.3650 | 0.0059 | 0.4453 | 0.0004 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0029 (21 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ -0.0069 (11 ações), MOVE_BENCH: Δ 0.0174 (41 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (11 ações)
| Jogador 7 | 92 | 23 | 18 | 51 | 0.0033 | -0.1077 | 0.0010 | 0.1102 | 0.0023 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0136 (22 ações), CRAFT_AND_EQUIP: Δ 0.0000 (4 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0081 (37 ações), PASS: Δ 0.0000 (13 ações), SELL: Δ 0.0214 (14 ações)
| Jogador 8 | 59 | 13 | 11 | 35 | -0.0027 | 0.0128 | -0.0072 | 0.2860 | 0.0045 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0077 (23 ações), MOVE_BENCH: Δ 0.0010 (20 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (15 ações)
- Jogador 1 — rounds avaliados: 24; correlação estrutural/combate: -0.015; posicional/combate: 0.243.
- Jogador 1 — combate positive: score estrutural prévio -0.307
  score posicional prévio 0.335
- Jogador 1 — combate negative: score estrutural prévio -0.305
  score posicional prévio 0.303
- Jogador 2 — rounds avaliados: 40; correlação estrutural/combate: -0.186; posicional/combate: -0.034.
- Jogador 2 — combate positive: score estrutural prévio -0.306
  score posicional prévio 0.359
- Jogador 2 — combate negative: score estrutural prévio -0.181
  score posicional prévio 0.367
- Jogador 3 — rounds avaliados: 27; correlação estrutural/combate: 0.263; posicional/combate: 0.020.
- Jogador 3 — combate positive: score estrutural prévio -0.134
  score posicional prévio 0.130
- Jogador 3 — combate negative: score estrutural prévio -0.207
  score posicional prévio 0.131
- Jogador 4 — rounds avaliados: 27; correlação estrutural/combate: -0.539; posicional/combate: -0.154.
- Jogador 4 — combate positive: score estrutural prévio -0.230
  score posicional prévio 0.242
- Jogador 4 — combate negative: score estrutural prévio 0.094
  score posicional prévio 0.255
- Jogador 5 — rounds avaliados: 21; correlação estrutural/combate: -0.028; posicional/combate: -0.360.
- Jogador 5 — combate positive: score estrutural prévio -0.552
  score posicional prévio 0.327
- Jogador 5 — combate negative: score estrutural prévio -0.359
  score posicional prévio 0.379
- Jogador 6 — rounds avaliados: 42; correlação estrutural/combate: -0.232; posicional/combate: 0.580.
- Jogador 6 — combate positive: score estrutural prévio -0.435
  score posicional prévio 0.528
- Jogador 6 — combate negative: score estrutural prévio -0.112
  score posicional prévio 0.339
- Jogador 7 — rounds avaliados: 42; correlação estrutural/combate: 0.165; posicional/combate: -0.200.
- Jogador 7 — combate positive: score estrutural prévio -0.086
  score posicional prévio 0.100
- Jogador 7 — combate negative: score estrutural prévio -0.148
  score posicional prévio 0.136
- Jogador 8 — rounds avaliados: 30; correlação estrutural/combate: -0.239; posicional/combate: -0.041.
- Jogador 8 — combate positive: score estrutural prévio -0.050
  score posicional prévio 0.287
- Jogador 8 — combate negative: score estrutural prévio 0.118
  score posicional prévio 0.297

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 71 | OK (71) | 1 | 0 | 0 | 9 | 1 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_Bloodthirster; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 1 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 125 | OK (125) | 7 | 1 | 1 | 0 | 8 | 1 |
- Jogador 2 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_LastWhisper, TFT_Item_Leviathan; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 79 | OK (79) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 3 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 3 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 4 | 79 | OK (79) | 0 | 1 | 0 | 12 | 1 | 0 |
- Jogador 4 — IDs equipados observados: TFT_Item_Bloodthirster; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 1 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 62 | OK (62) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 5 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
- Jogador 5 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 6 | 133 | OK (133) | 5 | 4 | 0 | 0 | 9 | 3 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemRapidfire, DA_18_EmblemSpellweaver, TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_Deathblade, TFT_Item_JeweledGauntlet, TFT_Item_RedBuff, TFT_Item_SpectralGauntlet; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 134 | OK (134) | 5 | 1 | 0 | 6 | 6 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_Leviathan, TFT_Item_SpectralGauntlet, TFT_Item_StatikkShiv; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 4 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 88 | OK (88) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 8 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 8 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.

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
| Jogador 1 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 2 | 14% → 18% | 33 → 39 | 3 | 5 → 5 | 0.025 | -0.810 |
| Jogador 1 | 2-7 | 3 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 39 → 46 | 2 | 5 → 5 | 0.024 | 0.000 |
| Jogador 1 | 3-1 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 18% → 18% | 46 → 54 | 3 | 5 → 5 | -0.013 | -0.861 |
| Jogador 1 | 3-2 | 3 | -4.000 | 2.000 | 0 → 0 | 2 → 2 | 18% → 18% | 54 → 68 | 0 | 5 → 5 | 0.091 | -0.908 |
| Jogador 1 | 3-3 | 3 | 0.000 | -10.000 | 0 → 0 | 2 → 1 | 18% → 18% | 68 → 86 | 0 | 5 → 5 | 0.000 | -0.958 |
| Jogador 1 | 3-4 | 3 | 4.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 86 → 102 | 0 | 5 → 5 | 0.028 | 0.000 |
| Jogador 1 | 3-5 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 0 | 18% → 18% | 102 → 114 | 2 | 5 → 5 | 0.000 | -0.878 |
| Jogador 1 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 114 → 127 | 0 | 5 → 5 | 0.000 | 0.954 |
| Jogador 1 | 3-7 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 127 → 133 | 4 | 5 → 5 | -0.008 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 133 → 146 | 0 | 5 → 6 | 0.011 | -0.955 |
| Jogador 1 | 4-2 | 3 | 6.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 146 → 152 | 5 | 6 → 6 | -0.004 | -0.875 |
| Jogador 1 | 4-3 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 21% → 21% | 152 → 158 | 5 | 6 → 6 | 0.000 | 0.950 |
| Jogador 1 | 4-4 | 3 | -4.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 158 → 166 | 2 | 6 → 6 | -0.140 | 0.000 |
| Jogador 1 | 4-5 | 3 | 6.000 | -10.000 | 0 → 0 | 0 → 0 | 21% → 21% | 166 → 178 | 0 | 6 → 6 | 0.039 | -0.875 |
| Jogador 1 | 4-6 | 3 | -30.000 | -12.000 | 0 → 0 | 0 → 0 | 21% → 0% | 178 → 179 | 0 | 6 → 6 | 0.043 | -0.875 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 15 ações e piorou em 13.
- Jogador 1 — estado final: ouro 179, nível 6, vida 1.0, colocação 7.
| Jogador 2 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.234 | 0.000 |
| Jogador 2 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.311 | 0.000 |
| Jogador 2 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.014 | 0.000 |
| Jogador 2 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.180 | 0.000 |
| Jogador 2 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 9 | 3 | 4 → 4 | 0.158 | 0.862 |
| Jogador 2 | 2-2 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 9 → 14 | 2 | 4 → 4 | -0.145 | 0.837 |
| Jogador 2 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 19 | 3 | 4 → 4 | 0.003 | 0.912 |
| Jogador 2 | 2-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 24 | 2 | 4 → 4 | -0.000 | 0.000 |
| Jogador 2 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 33 | 0 | 4 → 5 | 0.148 | 0.879 |
| Jogador 2 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 33 → 41 | 3 | 5 → 5 | 0.003 | 0.901 |
| Jogador 2 | 2-7 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 48 | 3 | 5 → 5 | -0.130 | 0.000 |
| Jogador 2 | 3-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 48 → 57 | 0 | 5 → 5 | 0.002 | -0.862 |
| Jogador 2 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 57 → 68 | 0 | 5 → 5 | 0.127 | 0.921 |
| Jogador 2 | 3-3 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | 0.010 | 0.983 |
| Jogador 2 | 3-4 | 3 | 2.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 94 | 0 | 5 → 5 | 0.003 | 0.000 |
| Jogador 2 | 3-5 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 94 → 108 | 0 | 5 → 5 | -0.128 | 0.937 |
| Jogador 2 | 3-6 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 108 → 123 | 0 | 5 → 5 | 0.016 | 0.937 |
| Jogador 2 | 3-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 123 → 137 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 137 → 150 | 0 | 5 → 6 | 0.000 | 0.978 |
| Jogador 2 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 150 → 161 | 3 | 6 → 6 | -0.039 | 0.978 |
| Jogador 2 | 4-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 161 → 168 | 3 | 6 → 6 | -0.007 | -0.875 |
| Jogador 2 | 4-4 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 168 → 176 | 2 | 6 → 6 | 0.123 | 0.000 |
| Jogador 2 | 4-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 176 → 184 | 3 | 6 → 6 | 0.010 | 0.933 |
| Jogador 2 | 4-6 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 184 → 194 | 2 | 6 → 6 | -0.130 | 0.978 |
| Jogador 2 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 194 → 207 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 5-1 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 207 → 222 | 0 | 6 → 6 | -0.003 | 1.002 |
| Jogador 2 | 5-2 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 222 → 236 | 0 | 6 → 6 | 0.007 | 0.985 |
| Jogador 2 | 5-3 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 236 → 249 | 0 | 6 → 6 | 0.000 | -0.967 |
| Jogador 2 | 5-4 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 249 → 255 | 4 | 6 → 6 | 0.196 | 0.000 |
| Jogador 2 | 5-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 255 → 269 | 0 | 6 → 6 | 0.037 | -0.967 |
| Jogador 2 | 5-6 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 269 → 277 | 3 | 6 → 6 | -0.077 | 0.728 |
| Jogador 2 | 5-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 277 → 290 | 0 | 6 → 6 | 0.100 | 0.000 |
| Jogador 2 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 290 → 302 | 0 | 6 → 6 | 0.027 | 0.768 |
| Jogador 2 | 6-2 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 302 → 309 | 3 | 6 → 6 | 0.000 | -0.738 |
| Jogador 2 | 6-3 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 309 → 322 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 322 → 332 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 332 → 343 | 0 | 6 → 7 | -0.029 | -0.983 |
| Jogador 2 | 6-6 | 4 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 343 → 351 | 3 | 7 → 7 | -0.075 | 0.739 |
| Jogador 2 | 6-7 | 4 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 25% → 25% | 351 → 358 | 3 | 7 → 7 | 0.058 | 0.000 |
| Jogador 2 | 7-1 | 3 | -34.000 | -8.000 | 0 → 0 | 0 → 0 | 25% → 0% | 358 → 355 | 3 | 7 → 7 | -0.153 | -1.000 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21; mudanças de composição: 0; posicionamento melhorou em 25 ações e piorou em 24.
- Jogador 2 — estado final: ouro 355, nível 7, vida 16.0, colocação 3.
| Jogador 3 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 3 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.018 | 0.000 |
| Jogador 3 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 3 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.145 | 0.000 |
| Jogador 3 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 7 | 4 | 4 → 4 | -0.025 | -0.860 |
| Jogador 3 | 2-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.137 | 0.862 |
| Jogador 3 | 2-3 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 12 | 5 | 4 → 4 | -0.020 | 0.821 |
| Jogador 3 | 2-4 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 15 | 3 | 4 → 4 | 0.014 | 0.000 |
| Jogador 3 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 18 | 3 | 4 → 5 | -0.026 | -0.810 |
| Jogador 3 | 2-6 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 18 → 23 | 2 | 5 → 5 | -0.015 | -0.845 |
| Jogador 3 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 1 | 18% → 18% | 23 → 28 | 3 | 5 → 5 | -0.027 | 0.000 |
| Jogador 3 | 3-1 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 28 → 33 | 3 | 5 → 5 | 0.014 | 0.937 |
| Jogador 3 | 3-2 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 33 → 43 | 0 | 5 → 5 | -0.004 | 0.967 |
| Jogador 3 | 3-3 | 3 | 2.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 43 → 54 | 0 | 5 → 5 | -0.003 | -0.846 |
| Jogador 3 | 3-4 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 54 → 62 | 2 | 5 → 5 | 0.005 | 0.000 |
| Jogador 3 | 3-5 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 62 → 75 | 0 | 5 → 5 | -0.023 | 0.937 |
| Jogador 3 | 3-6 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 75 → 89 | 0 | 5 → 5 | 0.020 | -0.894 |
| Jogador 3 | 3-7 | 3 | 0.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 89 → 104 | 0 | 5 → 5 | 0.020 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 18% → 18% | 104 → 121 | 0 | 5 → 6 | -0.011 | -0.921 |
| Jogador 3 | 4-2 | 3 | 6.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 121 → 128 | 4 | 6 → 6 | -0.020 | 0.961 |
| Jogador 3 | 4-3 | 3 | 0.000 | 14.000 | 0 → 0 | 1 → 1 | 21% → 21% | 128 → 133 | 7 | 6 → 6 | 0.000 | 0.987 |
| Jogador 3 | 4-4 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 21% → 21% | 133 → 139 | 5 | 6 → 6 | -0.040 | 0.000 |
| Jogador 3 | 4-5 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 139 → 146 | 3 | 6 → 6 | 0.001 | -0.905 |
| Jogador 3 | 4-6 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 146 → 159 | 0 | 6 → 6 | 0.024 | -0.921 |
| Jogador 3 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 159 → 172 | 0 | 6 → 6 | 0.030 | 0.000 |
| Jogador 3 | 5-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 172 → 185 | 0 | 6 → 6 | -0.017 | -0.950 |
| Jogador 3 | 5-2 | 3 | -24.000 | -32.000 | 0 → 0 | 1 → 0 | 21% → 0% | 185 → 188 | 0 | 6 → 6 | 0.036 | -0.933 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 23.
- Jogador 3 — estado final: ouro 188, nível 6, vida 11.0, colocação 6.
| Jogador 4 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.124 | 0.000 |
| Jogador 4 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.041 | 0.000 |
| Jogador 4 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | -0.153 | 0.000 |
| Jogador 4 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | 0.005 | 0.000 |
| Jogador 4 | 2-1 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 10 | 1 | 4 → 4 | 0.156 | -0.754 |
| Jogador 4 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 11 | 5 | 4 → 4 | -0.040 | -0.824 |
| Jogador 4 | 2-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 11 → 16 | 2 | 4 → 4 | -0.120 | 0.837 |
| Jogador 4 | 2-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 19 | 3 | 4 → 4 | -0.050 | 0.000 |
| Jogador 4 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 28 | 0 | 4 → 5 | 0.035 | 0.862 |
| Jogador 4 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 28 → 34 | 3 | 5 → 5 | 0.092 | 0.862 |
| Jogador 4 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 34 → 40 | 3 | 5 → 5 | 0.118 | 0.000 |
| Jogador 4 | 3-1 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 40 → 43 | 5 | 5 → 5 | 0.000 | -0.878 |
| Jogador 4 | 3-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 50 | 3 | 5 → 5 | 0.000 | 0.954 |
| Jogador 4 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 60 | 2 | 5 → 5 | 0.000 | -0.925 |
| Jogador 4 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 60 → 70 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 3-5 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 70 → 85 | 0 | 5 → 5 | 0.000 | 0.937 |
| Jogador 4 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 85 → 97 | 0 | 5 → 5 | 0.000 | -0.925 |
| Jogador 4 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 97 → 107 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 107 → 123 | 0 | 5 → 6 | 0.005 | -0.875 |
| Jogador 4 | 4-2 | 3 | 4.000 | 6.000 | 0 → 0 | 0 → 1 | 18% → 21% | 123 → 129 | 5 | 6 → 6 | 0.024 | -0.905 |
| Jogador 4 | 4-3 | 3 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 129 → 134 | 6 | 6 → 6 | 0.000 | -0.892 |
| Jogador 4 | 4-4 | 3 | 2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 134 → 141 | 4 | 6 → 6 | -0.074 | 0.000 |
| Jogador 4 | 4-5 | 3 | 6.000 | 0.000 | 0 → 1 | 1 → 1 | 21% → 21% | 141 → 149 | 3 | 6 → 6 | -0.163 | 0.961 |
| Jogador 4 | 4-6 | 3 | -2.000 | 0.000 | 1 → 0 | 1 → 1 | 21% → 21% | 149 → 160 | 0 | 6 → 6 | 0.058 | 0.000 |
| Jogador 4 | 4-7 | 2 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 160 → 175 | 0 | 6 → 6 | 0.030 | 0.000 |
| Jogador 4 | 5-1 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 175 → 188 | 0 | 6 → 6 | 0.127 | -0.967 |
| Jogador 4 | 5-2 | 3 | -26.000 | -30.000 | 0 → 0 | 1 → 0 | 21% → 0% | 188 → 191 | 0 | 6 → 6 | -0.124 | -0.933 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, IMMEDIATE_UPGRADE: 1, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 17 ações e piorou em 15.
- Jogador 4 — estado final: ouro 191, nível 6, vida 10.0, colocação 5.
| Jogador 5 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.100 | 0.000 |
| Jogador 5 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.012 | 0.000 |
| Jogador 5 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.030 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | -0.145 | 0.000 |
| Jogador 5 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 7 | 3 | 4 → 4 | -0.002 | -0.810 |
| Jogador 5 | 2-2 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.005 | -0.791 |
| Jogador 5 | 2-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 17 | 0 | 4 → 4 | -0.005 | -0.774 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 24 | 0 | 4 → 4 | 0.002 | 0.000 |
| Jogador 5 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 32 | 0 | 4 → 5 | 0.167 | -0.827 |
| Jogador 5 | 2-6 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 1 | 14% → 18% | 32 → 40 | 2 | 5 → 5 | 0.011 | -0.810 |
| Jogador 5 | 2-7 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 40 → 49 | 1 | 5 → 5 | -0.172 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 49 → 59 | 2 | 5 → 5 | 0.001 | -0.878 |
| Jogador 5 | 3-2 | 3 | -2.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 59 → 70 | 2 | 5 → 5 | -0.025 | -0.894 |
| Jogador 5 | 3-3 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 70 → 81 | 0 | 5 → 5 | 0.005 | 0.905 |
| Jogador 5 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 81 → 91 | 0 | 5 → 5 | -0.001 | 0.000 |
| Jogador 5 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 91 → 101 | 0 | 5 → 5 | 0.089 | -0.942 |
| Jogador 5 | 3-6 | 3 | -2.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 101 → 113 | 0 | 5 → 5 | -0.005 | -0.894 |
| Jogador 5 | 3-7 | 3 | 2.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 113 → 126 | 0 | 5 → 5 | -0.129 | 0.000 |
| Jogador 5 | 4-1 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 126 → 139 | 0 | 5 → 6 | 0.205 | -0.921 |
| Jogador 5 | 4-2 | 3 | 10.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 139 → 146 | 4 | 6 → 6 | 0.049 | -0.921 |
| Jogador 5 | 4-3 | 3 | -30.000 | -8.000 | 0 → 0 | 1 → 0 | 21% → 0% | 146 → 143 | 3 | 6 → 6 | -0.133 | -0.933 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 10, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 18.
- Jogador 5 — estado final: ouro 143, nível 6, vida 7.0, colocação 8.
| Jogador 6 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.138 | 0.000 |
| Jogador 6 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.013 | 0.000 |
| Jogador 6 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.014 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | 0.231 | 0.000 |
| Jogador 6 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 8 | 3 | 4 → 4 | -0.066 | 0.912 |
| Jogador 6 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 8 → 12 | 3 | 4 → 4 | -0.036 | 0.871 |
| Jogador 6 | 2-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 18 | 2 | 4 → 4 | 0.100 | 0.854 |
| Jogador 6 | 2-4 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 25 | 0 | 4 → 4 | -0.195 | 0.000 |
| Jogador 6 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 25 → 34 | 0 | 4 → 5 | 0.139 | 0.912 |
| Jogador 6 | 2-6 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 34 → 43 | 2 | 5 → 5 | -0.016 | 0.837 |
| Jogador 6 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 54 | 0 | 5 → 5 | -0.047 | 0.000 |
| Jogador 6 | 3-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 68 | 0 | 5 → 5 | -0.161 | 0.922 |
| Jogador 6 | 3-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | 0.208 | 0.937 |
| Jogador 6 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 96 | 0 | 5 → 5 | -0.039 | 1.017 |
| Jogador 6 | 3-4 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 96 → 109 | 0 | 5 → 5 | -0.169 | 0.000 |
| Jogador 6 | 3-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 109 → 123 | 0 | 5 → 5 | 0.199 | 1.000 |
| Jogador 6 | 3-6 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 123 → 139 | 0 | 5 → 5 | -0.199 | 0.954 |
| Jogador 6 | 3-7 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 139 → 154 | 0 | 5 → 5 | 0.169 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 154 → 170 | 0 | 5 → 6 | 0.008 | 1.011 |
| Jogador 6 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 170 → 181 | 3 | 6 → 6 | 0.163 | 0.933 |
| Jogador 6 | 4-3 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 181 → 191 | 4 | 6 → 6 | -0.034 | 0.933 |
| Jogador 6 | 4-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 191 → 201 | 3 | 6 → 6 | 0.005 | 0.000 |
| Jogador 6 | 4-5 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 201 → 213 | 2 | 6 → 6 | 0.029 | 0.961 |
| Jogador 6 | 4-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 213 → 224 | 3 | 6 → 6 | 0.000 | 0.987 |
| Jogador 6 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 224 → 237 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 5-1 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 237 → 253 | 0 | 6 → 6 | -0.007 | 1.018 |
| Jogador 6 | 5-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 253 → 267 | 0 | 6 → 6 | 0.007 | 1.041 |
| Jogador 6 | 5-3 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 267 → 283 | 0 | 6 → 6 | 0.000 | 1.018 |
| Jogador 6 | 5-4 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 283 → 299 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 5-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 299 → 316 | 0 | 6 → 6 | 0.000 | 1.018 |
| Jogador 6 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 316 → 326 | 0 | 6 → 6 | -0.022 | -0.687 |
| Jogador 6 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 326 → 336 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 6-1 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 336 → 344 | 3 | 6 → 6 | 0.001 | -0.725 |
| Jogador 6 | 6-2 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 344 → 355 | 3 | 6 → 6 | -0.007 | 0.000 |
| Jogador 6 | 6-3 | 4 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 355 → 370 | 0 | 6 → 6 | 0.000 | -0.725 |
| Jogador 6 | 6-4 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 370 → 378 | 3 | 6 → 6 | 0.003 | 0.000 |
| Jogador 6 | 6-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 378 → 392 | 0 | 6 → 7 | 0.000 | 0.000 |
| Jogador 6 | 6-6 | 4 | 10.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 392 → 398 | 5 | 7 → 7 | 0.014 | -0.700 |
| Jogador 6 | 6-7 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 398 → 406 | 3 | 7 → 7 | 0.000 | 0.000 |
| Jogador 6 | 7-1 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 406 → 414 | 3 | 7 → 7 | 0.000 | 1.078 |
| Jogador 6 | 7-2 | 4 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 25% → 25% | 414 → 420 | 4 | 7 → 7 | -0.106 | -0.725 |
| Jogador 6 | 7-3 | 4 | -40.000 | -20.000 | 0 → 0 | 0 → 0 | 25% → 0% | 420 → 416 | 4 | 7 → 7 | 0.024 | -0.725 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21; mudanças de composição: 0; posicionamento melhorou em 28 ações e piorou em 24.
- Jogador 6 — estado final: ouro 416, nível 7, vida 16.0, colocação 2.
| Jogador 7 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.038 | 0.000 |
| Jogador 7 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.001 | 0.000 |
| Jogador 7 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.011 | 0.000 |
| Jogador 7 | 1-4 | 3 | -2.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 7 | 1 | 3 → 4 | 0.001 | 0.000 |
| Jogador 7 | 2-1 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 10 | 2 | 4 → 4 | -0.005 | -0.827 |
| Jogador 7 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 13 | 3 | 4 → 4 | 0.022 | -0.810 |
| Jogador 7 | 2-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 17 | 3 | 4 → 4 | 0.008 | -0.807 |
| Jogador 7 | 2-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 21 | 3 | 4 → 4 | -0.034 | 0.000 |
| Jogador 7 | 2-5 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 26 | 2 | 4 → 5 | 0.090 | -0.810 |
| Jogador 7 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 26 → 31 | 3 | 5 → 5 | 0.034 | 0.862 |
| Jogador 7 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 31 → 35 | 3 | 5 → 5 | -0.015 | 0.000 |
| Jogador 7 | 3-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 35 → 43 | 2 | 5 → 5 | -0.148 | 0.921 |
| Jogador 7 | 3-2 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 52 | 0 | 5 → 5 | 0.087 | -0.878 |
| Jogador 7 | 3-3 | 3 | 4.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 52 → 65 | 0 | 5 → 5 | -0.087 | 0.905 |
| Jogador 7 | 3-4 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 65 → 76 | 0 | 5 → 5 | 0.079 | 0.000 |
| Jogador 7 | 3-5 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 76 → 88 | 0 | 5 → 5 | 0.007 | -0.878 |
| Jogador 7 | 3-6 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 88 → 101 | 0 | 5 → 5 | -0.061 | -0.878 |
| Jogador 7 | 3-7 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 101 → 117 | 0 | 5 → 5 | 0.040 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 117 → 129 | 2 | 5 → 6 | 0.014 | 0.933 |
| Jogador 7 | 4-2 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 129 → 135 | 4 | 6 → 6 | -0.007 | -0.875 |
| Jogador 7 | 4-3 | 3 | 0.000 | 14.000 | 0 → 0 | 0 → 1 | 21% → 21% | 135 → 139 | 7 | 6 → 6 | 0.000 | 0.961 |
| Jogador 7 | 4-4 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 2 | 21% → 21% | 139 → 146 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 4-5 | 3 | 2.000 | 2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 146 → 154 | 2 | 6 → 6 | -0.011 | -0.905 |
| Jogador 7 | 4-6 | 3 | -2.000 | -2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 154 → 167 | 0 | 6 → 6 | 0.011 | 0.933 |
| Jogador 7 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 167 → 177 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 5-1 | 3 | 2.000 | -6.000 | 0 → 0 | 2 → 2 | 21% → 21% | 177 → 191 | 0 | 6 → 6 | 0.013 | 0.985 |
| Jogador 7 | 5-2 | 3 | 2.000 | -6.000 | 0 → 0 | 2 → 2 | 21% → 21% | 191 → 205 | 0 | 6 → 6 | 0.010 | 0.985 |
| Jogador 7 | 5-3 | 3 | 0.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 205 → 217 | 0 | 6 → 6 | 0.000 | -0.933 |
| Jogador 7 | 5-4 | 3 | -2.000 | -4.000 | 0 → 0 | 2 → 1 | 21% → 21% | 217 → 230 | 0 | 6 → 6 | -0.055 | 0.000 |
| Jogador 7 | 5-5 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 230 → 245 | 0 | 6 → 6 | 0.000 | 1.018 |
| Jogador 7 | 5-6 | 4 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 245 → 252 | 3 | 6 → 6 | 0.013 | 0.000 |
| Jogador 7 | 5-7 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 0 | 21% → 21% | 252 → 265 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 265 → 275 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 275 → 287 | 0 | 6 → 6 | 0.000 | 0.784 |
| Jogador 7 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 287 → 299 | 0 | 6 → 6 | 0.000 | 0.771 |
| Jogador 7 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 299 → 310 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 310 → 322 | 0 | 6 → 7 | -0.011 | 1.045 |
| Jogador 7 | 6-6 | 4 | 6.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 25% | 322 → 327 | 6 | 7 → 7 | 0.038 | 0.000 |
| Jogador 7 | 6-7 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 327 → 335 | 3 | 7 → 7 | 0.108 | 0.000 |
| Jogador 7 | 7-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 335 → 346 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 7-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 346 → 359 | 0 | 7 → 7 | -0.108 | 0.783 |
| Jogador 7 | 7-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 359 → 360 | 0 | 7 → 7 | 0.108 | 0.781 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 30 ações e piorou em 20.
- Jogador 7 — estado final: ouro 360, nível 7, vida 9.0, colocação 1.
| Jogador 8 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 8 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.290 | 0.000 |
| Jogador 8 | 1-3 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 5 | 1 | 3 → 3 | 0.273 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | -0.001 | 0.000 |
| Jogador 8 | 2-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 12 | 2 | 4 → 4 | -0.123 | 0.879 |
| Jogador 8 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 17 | 3 | 4 → 4 | 0.100 | 0.837 |
| Jogador 8 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 20 | 3 | 4 → 4 | -0.029 | -0.791 |
| Jogador 8 | 2-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 20 → 23 | 3 | 4 → 4 | 0.046 | 0.000 |
| Jogador 8 | 2-5 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 28 | 3 | 4 → 5 | 0.028 | 0.862 |
| Jogador 8 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 28 → 32 | 3 | 5 → 5 | 0.001 | -0.791 |
| Jogador 8 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 32 → 36 | 3 | 5 → 5 | -0.142 | 0.000 |
| Jogador 8 | 3-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 36 → 41 | 4 | 5 → 5 | 0.014 | 0.937 |
| Jogador 8 | 3-2 | 3 | -2.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 45 | 4 | 5 → 5 | 0.119 | -0.861 |
| Jogador 8 | 3-3 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 1 | 18% → 18% | 45 → 52 | 3 | 5 → 5 | 0.003 | -0.846 |
| Jogador 8 | 3-4 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 52 → 67 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 3-5 | 3 | 4.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 67 → 81 | 0 | 5 → 5 | 0.023 | -0.878 |
| Jogador 8 | 3-6 | 3 | 2.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 81 → 93 | 0 | 5 → 5 | -0.006 | 0.983 |
| Jogador 8 | 3-7 | 3 | 2.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 93 → 106 | 0 | 5 → 5 | -0.003 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 106 → 120 | 0 | 5 → 6 | 0.017 | 0.978 |
| Jogador 8 | 4-2 | 3 | 8.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 21% | 120 → 125 | 7 | 6 → 6 | 0.063 | 0.933 |
| Jogador 8 | 4-3 | 3 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 125 → 129 | 6 | 6 → 6 | 0.004 | -0.905 |
| Jogador 8 | 4-4 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 21% → 21% | 129 → 134 | 5 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 4-5 | 3 | -2.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 134 → 142 | 2 | 6 → 6 | 0.003 | 0.000 |
| Jogador 8 | 4-6 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 142 → 152 | 3 | 6 → 6 | 0.000 | -0.933 |
| Jogador 8 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 152 → 165 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 165 → 176 | 3 | 6 → 6 | 0.000 | -0.933 |
| Jogador 8 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 176 → 187 | 3 | 6 → 6 | 0.000 | -0.983 |
| Jogador 8 | 5-3 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 187 → 204 | 0 | 6 → 6 | 0.000 | 0.985 |
| Jogador 8 | 5-4 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 204 → 217 | 0 | 6 → 6 | -0.057 | 0.000 |
| Jogador 8 | 5-5 | 3 | -30.000 | -34.000 | 0 → 0 | 1 → 0 | 21% → 0% | 217 → 223 | 0 | 6 → 6 | -0.141 | -0.967 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 22, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 21 ações e piorou em 12.
- Jogador 8 — estado final: ouro 223, nível 6, vida 5.0, colocação 4.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 16 | 9 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 21 | 13 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 21 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Jogador 4 | 23 | 12 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| Jogador 5 | 11 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 21 | 11 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 22 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 23 | 15 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **4**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 16 | 0 | 9 | 0 | 62 | 0 |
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
- Jogador 1 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (14, step 41): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (16, step 47): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (20, step 58): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (20, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (21, step 62): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (22, step 64): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (23, step 67): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (24, step 70): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 21 | 0 | 13 | 0 | 100 | 0 |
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
- Jogador 2 — BUY (11, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (12, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (20, step 58): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (22, step 64): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (23, step 67): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (24, step 70): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (25, step 73): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (26, step 75): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (26, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (27, step 78): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (27, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (28, step 81): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (29, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (29, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (30, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (31, step 90): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (31, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (31, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (32, step 94): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (34, step 103): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (35, step 105): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (35, step 106): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (35, step 107): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (38, step 116): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (38, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (38, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (39, step 120): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (39, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (39, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (40, step 124): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (40, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 21 | 0 | 12 | 0 | 69 | 0 |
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
- Jogador 3 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (17, step 50): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (18, step 53): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (19, step 56): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 58): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 65): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (23, step 67): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (24, step 70): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (25, step 73): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (26, step 75): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (26, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (27, step 78): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (27, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 23 | 0 | 12 | 0 | 66 | 0 |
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
- Jogador 4 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (12, step 34): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (13, step 37): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (14, step 41): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (15, step 44): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (16, step 47): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (18, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (19, step 56): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (20, step 58): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (20, step 59): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (22, step 64): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (22, step 65): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (23, step 67): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (24, step 70): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (25, step 73): ouro gasto realizado=0.0, ouro recuperado=5.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (26, step 75): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (26, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (27, step 78): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (27, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 11 | 0 | 3 | 0 | 65 | 0 |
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
- Jogador 5 — BUY (12, step 34): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (13, step 37): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (14, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (15, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (16, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 21 | 0 | 11 | 0 | 111 | 0 |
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
- Jogador 6 — BUY (24, step 70): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (26, step 75): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (26, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (27, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (28, step 81): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (29, step 84): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (30, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (32, step 94): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (32, step 95): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (33, step 99): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (34, step 101): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (34, step 102): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (34, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (35, step 105): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (36, step 110): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (36, step 111): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (37, step 113): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (38, step 116): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (38, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (38, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (39, step 122): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (40, step 124): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (41, step 127): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (41, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (41, step 129): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (42, step 131): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (42, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (42, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 22 | 0 | 14 | 0 | 107 | 0 |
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
- Jogador 7 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (18, step 53): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (19, step 56): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (20, step 58): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (20, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (22, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (23, step 67): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (24, step 70): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (25, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (26, step 75): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (26, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (27, step 78): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (27, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (28, step 81): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (28, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (29, step 84): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (29, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (30, step 87): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (31, step 90): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (31, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (31, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (32, step 94): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (38, step 116): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (38, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (38, step 118): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (39, step 120): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (39, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (39, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (40, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 127): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (42, step 131): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (42, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (42, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 23 | 0 | 15 | 0 | 76 | 0 |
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
- Jogador 8 — BUY (14, step 40): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (15, step 44): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (20, step 59): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (22, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (22, step 65): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (23, step 67): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (24, step 70): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (24, step 71): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (25, step 73): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (26, step 75): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (26, step 76): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (27, step 78): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (27, step 79): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (28, step 81): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (28, step 82): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (29, step 84): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (29, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (30, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (30, step 88): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 46 | 22 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 21 | 0 |
- **Jogador 1 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 1 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 13** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 14** — ações: SELL=2.
- **Jogador 1 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 16** — ações: BUY=1, SELL=1.
- **Jogador 1 · round 17** — ações: SELL=1.
- **Jogador 1 · round 18** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 19** — ações: SELL=1.
- **Jogador 1 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 20** — ações: BUY=2.
- **Jogador 1 · round 21** — ações: BUY=2.
- **Jogador 1 · round 22** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 23** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 24** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 3** — ações: BUY=2.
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
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 13 MOVE, step 19 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 19 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 13 MOVE, step 19 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 19 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 20 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 25 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 34 BUY, step 55 SELL, step 58 BUY. DA_18_MasterYi_AD: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 53 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 2 | 77 | 30 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 26 | 0 |
- **Jogador 2 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 2 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 12** — ações: MOVE=2.
- **Jogador 2 · round 13** — ações: MOVE=2.
- **Jogador 2 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 18** — ações: SELL=1.
- **Jogador 2 · round 19** — ações: HOLD=2.
- **Jogador 2 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 22** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 24** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 25** — ações: SELL=1.
- **Jogador 2 · round 26** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 27** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 28** — ações: SELL=1.
- **Jogador 2 · round 29** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 30** — ações: SELL=1.
- **Jogador 2 · round 31** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 32** — ações: SELL=1.
- **Jogador 2 · round 34** — ações: BUY=1.
- **Jogador 2 · round 35** — ações: BUY=1, SELL=2.
- **Jogador 2 · round 36** — ações: HOLD=3.
- **Jogador 2 · round 37** — ações: HOLD=2.
- **Jogador 2 · round 38** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 39** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 40** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 9** — ações: MOVE=2.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 47 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 7 BUY, step 46 SELL, step 64 BUY. DA_18_Sejuani: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 68 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 76 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 67 BUY, step 87 SELL, step 90 BUY. DA_18_Azir: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 91 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 13 BUY, step 52 SELL, step 106 BUY. DA_Vi18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 2 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 58 BUY, step 75 SELL, step 116 BUY. DA_CrimsonRaptor18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 91 MOVE, step 117 MOVE, step 118 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 91 MOVE, step 92 MOVE, step 122 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 121 MOVE, step 122 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 3 | 53 | 17 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 16 | 0 |
- **Jogador 3 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 3 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 13** — ações: MOVE=2.
- **Jogador 3 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 15** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 17** — ações: SELL=2.
- **Jogador 3 · round 18** — ações: SELL=2.
- **Jogador 3 · round 19** — ações: SELL=2.
- **Jogador 3 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 20** — ações: BUY=2.
- **Jogador 3 · round 21** — ações: BUY=2.
- **Jogador 3 · round 22** — ações: BUY=2.
- **Jogador 3 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 24** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 25** — ações: SELL=1.
- **Jogador 3 · round 26** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 27** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 5** — ações: BUY=2.
- **Jogador 3 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 7** — ações: BUY=2.
- **Jogador 3 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 44 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 10 BUY, step 40 SELL, step 59 BUY. DA_Gromp18_AP: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 47 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 68 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 76 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 4 | 52 | 10 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 9 | 0 |
- **Jogador 4 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 4 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 12** — ações: BUY=2.
- **Jogador 4 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 14** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 15** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 16** — ações: SELL=2.
- **Jogador 4 · round 17** — ações: SELL=1.
- **Jogador 4 · round 18** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 19** — ações: SELL=2.
- **Jogador 4 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 20** — ações: BUY=2.
- **Jogador 4 · round 21** — ações: BUY=2.
- **Jogador 4 · round 22** — ações: BUY=2.
- **Jogador 4 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 24** — ações: MOVE=1, SELL=1.
- **Jogador 4 · round 25** — ações: SELL=1.
- **Jogador 4 · round 26** — ações: MOVE=1, SELL=1.
- **Jogador 4 · round 27** — ações: MOVE=1, SELL=1.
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
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 32 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 44 BUY, step 46 SELL, step 58 BUY. DA_18_Yunara: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 76 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 5 | 42 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 0 |
- **Jogador 5 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 5 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 14** — ações: MOVE=2.
- **Jogador 5 · round 15** — ações: MOVE=2.
- **Jogador 5 · round 16** — ações: MOVE=2.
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
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 19 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 22 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 8 MOVE, step 11 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 22 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 38 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 40 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 40 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 43 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 44 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 29 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 46 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 43 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 44 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 47 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 47 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 50 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 53 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 53 MOVE, step 56 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 50 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 56 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 59 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 6 | 74 | 48 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 44 | 0 |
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
- **Jogador 6 · round 24** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 26** — ações: MOVE=1, SELL=1.
- **Jogador 6 · round 27** — ações: MOVE=1.
- **Jogador 6 · round 28** — ações: SELL=1.
- **Jogador 6 · round 29** — ações: SELL=1.
- **Jogador 6 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 30** — ações: SELL=1.
- **Jogador 6 · round 32** — ações: BUY=1, SELL=1.
- **Jogador 6 · round 33** — ações: BUY=1.
- **Jogador 6 · round 34** — ações: BUY=1, MOVE=1, SELL=1.
- **Jogador 6 · round 35** — ações: SELL=1.
- **Jogador 6 · round 36** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 37** — ações: SELL=1.
- **Jogador 6 · round 38** — ações: BUY=1, MOVE=2.
- **Jogador 6 · round 39** — ações: BUY=1.
- **Jogador 6 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 40** — ações: BUY=1.
- **Jogador 6 · round 41** — ações: BUY=1, MOVE=2.
- **Jogador 6 · round 42** — ações: BUY=1, MOVE=2.
- **Jogador 6 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 8** — ações: MOVE=2.
- **Jogador 6 · round 9** — ações: MOVE=2.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 22 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 22 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 25 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 40 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 41 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 40 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 43 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 44 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 43 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 46 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 46 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 47 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 50 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 44 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 50 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 10 BUY, step 49 SELL, step 67 BUY. DA_Murkwolf18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 71 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 76 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 94 BUY, step 95 SELL, step 99 BUY. DA_18_Cassiopeia: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 70 BUY, step 87 SELL, step 102 BUY. DA_18_KhaZix: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 76 MOVE, step 79 MOVE, step 103 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 111 MOVE, step 117 MOVE, step 118 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 99 BUY, step 101 SELL, step 124 BUY. DA_18_Cassiopeia: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 118 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 128 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 128 MOVE, step 129 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 128 MOVE, step 132 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 7 | 86 | 43 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 41 | 0 |
- **Jogador 7 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 7 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 13** — ações: MOVE=2.
- **Jogador 7 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 18** — ações: SELL=2.
- **Jogador 7 · round 19** — ações: BUY=1, SELL=1.
- **Jogador 7 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 20** — ações: BUY=2.
- **Jogador 7 · round 21** — ações: BUY=2.
- **Jogador 7 · round 22** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 24** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 25** — ações: MOVE=1.
- **Jogador 7 · round 26** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 27** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 28** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 29** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 30** — ações: SELL=1.
- **Jogador 7 · round 31** — ações: BUY=1, MOVE=2.
- **Jogador 7 · round 32** — ações: SELL=1.
- **Jogador 7 · round 34** — ações: HOLD=3.
- **Jogador 7 · round 35** — ações: HOLD=3.
- **Jogador 7 · round 36** — ações: HOLD=3.
- **Jogador 7 · round 37** — ações: HOLD=2.
- **Jogador 7 · round 38** — ações: BUY=2, MOVE=1.
- **Jogador 7 · round 39** — ações: BUY=1, MOVE=2.
- **Jogador 7 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 40** — ações: MOVE=1.
- **Jogador 7 · round 41** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 42** — ações: MOVE=3.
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
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 44 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 13 BUY, step 49 SELL, step 56 BUY. DA_18_Alistar: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 25 BUY, step 46 SELL, step 58 BUY. DA_18_Sejuani: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 71 MOVE, step 73 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 73 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 73 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 71 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 73 MOVE, step 76 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 73 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 76 MOVE, step 79 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 73 MOVE, step 82 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 82 MOVE, step 85 MOVE, step 91 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 91 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 79 MOVE, step 82 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 121 MOVE, step 122 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 91 MOVE, step 122 MOVE, step 125 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 121 MOVE, step 122 MOVE, step 127 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 121 MOVE, step 125 MOVE, step 127 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 122 MOVE, step 125 MOVE, step 128 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 122 MOVE, step 127 MOVE, step 128 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 128 MOVE, step 131 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 91 MOVE, step 92 MOVE, step 131 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 127 MOVE, step 128 MOVE, step 132 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 92 MOVE, step 131 MOVE, step 132 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 128 MOVE, step 132 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 127 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 8 | 59 | 22 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 18 | 0 |
- **Jogador 8 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 8 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 14** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 15** — ações: SELL=2.
- **Jogador 8 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 18** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 19** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 20** — ações: BUY=2.
- **Jogador 8 · round 21** — ações: BUY=2.
- **Jogador 8 · round 22** — ações: BUY=2.
- **Jogador 8 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 24** — ações: BUY=1, SELL=1.
- **Jogador 8 · round 25** — ações: SELL=1.
- **Jogador 8 · round 26** — ações: BUY=1, SELL=1.
- **Jogador 8 · round 27** — ações: BUY=1, SELL=1.
- **Jogador 8 · round 28** — ações: SELL=2.
- **Jogador 8 · round 29** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 30** — ações: SELL=2.
- **Jogador 8 · round 4** — ações: BUY=1, MOVE=1.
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
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 41 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 47 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 50 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 31 BUY, step 46 SELL, step 59 BUY. DA_Vi18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 28 BUY, step 52 SELL, step 61 BUY. DA_18_Diana: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 13 BUY, step 55 SELL, step 67 BUY. DA_18_Teemo: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 19 BUY, step 44 SELL, step 71 BUY. DA_18_Cassiopeia: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 68 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| MEDIUM | Sessão | ? | — | TRAINING_PROVENANCE_INCOMPLETE | A proveniência do checkpoint não pôde ser confirmada integralmente; consulte o relatório específico. |
| MEDIUM | Jogador 1 | 3-6 | 49 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 1 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-2 | 285 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-5 | 429 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-6 | 478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-7 | 526 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 574 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-3 | 1017 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-4 | 1067 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-5 | 1117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-6 | 1166 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-6 | 1167 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 2 | 6-3 | 105 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Rammus) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 6-3 | 107 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Vi18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 2 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-1 | 45 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-2 | 285 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-2 | 286 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-3 | 334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-4 | 383 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-6 | 479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-7 | 527 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 528 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-1 | 576 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-1 | 577 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-2 | 625 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-3 | 673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-4 | 722 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-5 | 770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-5 | 771 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-6 | 819 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-6 | 820 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-7 | 869 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-7 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-1 | 906 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-1 | 907 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-2 | 955 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-2 | 956 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-3 | 1004 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-3 | 1005 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-4 | 1053 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1101 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1149 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-6 | 1150 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-7 | 1187 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1235 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-1 | 1236 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1284 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-2 | 1285 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-3 | 1335 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-4 | 1386 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-4 | 1387 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-5 | 1439 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-5 | 1440 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-6 | 1505 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-6 | 1506 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-7 | 1556 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-7 | 1557 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-1 | 1622 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-1 | 1623 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-2 | 1687 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-2 | 1688 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-3 | 1751 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-3 | 1752 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-4 | 1792 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-4 | 1793 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-5 | 1832 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-5 | 1833 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-6 | 1900 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-6 | 1901 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-7 | 1966 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 7-1 | 2018 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 7-1 | 2019 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 7-2 | 2056 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 7-2 | 2057 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 7-3 | 2094 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 7-3 | 2095 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-4 | 188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 2-5 | 430 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-6 | 478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 526 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 575 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 720 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 768 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 865 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 913 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 962 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1011 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 1060 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1109 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1159 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1196 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1244 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1294 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-2 | 1295 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 4 | 4-1 | 55 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Warwick) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 4 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-3 | 140 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-3 | 332 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-4 | 381 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-5 | 429 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-6 | 478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-4 | 1062 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-5 | 1110 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-5 | 1111 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-6 | 1159 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-6 | 1160 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-7 | 1196 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-7 | 1197 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-1 | 1246 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-2 | 1295 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-2 | 1296 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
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
| LOW | Jogador 5 | 3-1 | 579 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-2 | 627 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-3 | 675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-4 | 723 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-7 | 868 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-2 | 964 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 1013 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-3 | 1014 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 6 | 5-7 | 95 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 6-2 | 101 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 6 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-1 | 45 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-3 | 141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 2-4 | 382 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 526 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 527 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-1 | 575 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-4 | 720 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 865 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 866 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-1 | 915 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 916 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-2 | 966 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-3 | 1014 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-4 | 1062 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-5 | 1112 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1160 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-7 | 1197 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-1 | 1248 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-2 | 1300 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-3 | 1353 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-4 | 1404 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-5 | 1457 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-6 | 1522 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-7 | 1572 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-1 | 1636 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-2 | 1701 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-3 | 1768 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-4 | 1834 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-5 | 1888 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-6 | 1956 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-7 | 2021 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 7-1 | 2074 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 7-2 | 2142 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 7-2 | 2143 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 7-3 | 2211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 7-3 | 2212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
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
| LOW | Jogador 7 | 2-6 | 483 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-6 | 484 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-7 | 532 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 533 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-1 | 582 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-1 | 583 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-2 | 631 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 632 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-3 | 681 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 682 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-4 | 731 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 732 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-5 | 780 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 781 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-6 | 829 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 830 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-7 | 878 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 879 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-1 | 927 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 928 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-2 | 976 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 977 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-3 | 1026 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1027 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-4 | 1076 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1077 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-5 | 1125 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1126 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-6 | 1174 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1175 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-7 | 1211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-1 | 1260 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1261 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-2 | 1309 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1310 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-3 | 1358 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1359 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-4 | 1408 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-4 | 1409 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-5 | 1458 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-5 | 1459 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-6 | 1519 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-6 | 1520 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-7 | 1570 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-7 | 1571 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-1 | 1634 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-1 | 1635 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-2 | 1673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-2 | 1674 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-3 | 1712 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-3 | 1713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-4 | 1751 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-4 | 1752 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-5 | 1789 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-5 | 1790 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-6 | 1851 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 6-6 | 1852 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-7 | 1913 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-1 | 1965 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-2 | 2028 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 7-2 | 2029 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-3 | 2093 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| MEDIUM | Jogador 8 | 5-3 | 82 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Hecarim) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 8 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-2 | 92 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-1 | 575 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-2 | 623 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-7 | 865 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-1 | 914 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-2 | 962 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-3 | 1012 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-4 | 1062 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-5 | 1110 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-6 | 1160 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-7 | 1196 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-1 | 1247 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-2 | 1296 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-3 | 1345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-4 | 1394 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-5 | 1445 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-5 | 1446 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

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
