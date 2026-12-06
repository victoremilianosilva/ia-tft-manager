<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **16**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **4066**
- Achados: **316**
- CRITICAL: 0 | HIGH: 2 | MEDIUM: 0 | LOW: 314

## Metadados da sessão

- Match ID: 093b9d5a-53fb-42fa-bbcc-d262c01aa908
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: a523f13cb8d7bc171f12793621c052822095eb7a32f9140562941b88c1cd6cff
- Policy: TFTPolicy | Observation dim: 1 | Action dims: [9, 5, 9, 28, 28, 28]
- Sidecars estruturados descobertos: 8

- Decisões analisadas enquanto os jogadores estavam vivos: **3223**
- Entradas posteriores à eliminação ignoradas: **843**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 230 | 8 | 19 | 0 | 0 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 189 | 7 | 9 | 0 | 0 | 0 | 0 | sim | 0 |
| Jogador 7 | 342 | 9 | 28 | 0 | 1 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings posicionamento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 96 | 1 | 0 | 9 | 0 | 17 | 68 | 0.0000 | 0 | 43 |
- Jogador 1 — ações por estratégia: None::BUY: 1, None::BUY_XP: 9, None::ITEM: 1, None::MOVE_BENCH: 2, None::MOVE_BOARD: 66, None::PASS: 17
- Jogador 1 — recompensas por ação: BUY: média 0.0000 (n=1), BUY_XP: média 0.0000 (n=9), ITEM: média 0.0000 (n=1), MOVE_BENCH: média 0.0000 (n=2), MOVE_BOARD: média 0.0000 (n=66), PASS: média 0.0000 (n=17)
| Jogador 2 | 72 | 0 | 0 | 6 | 0 | 15 | 51 | 0.0000 | 0 | 38 |
- Jogador 2 — ações por estratégia: None::BUY_XP: 6, None::MOVE_BENCH: 1, None::MOVE_BOARD: 50, None::PASS: 15
- Jogador 2 — recompensas por ação: BUY_XP: média 0.0000 (n=6), MOVE_BENCH: média 0.0000 (n=1), MOVE_BOARD: média 0.0000 (n=50), PASS: média 0.0000 (n=15)
| Jogador 3 | 111 | 1 | 0 | 21 | 0 | 13 | 72 | 0.0000 | 0 | 46 |
- Jogador 3 — ações por estratégia: None::BUY: 1, None::BUY_XP: 21, None::ITEM: 4, None::MOVE_BENCH: 2, None::MOVE_BOARD: 70, None::PASS: 13
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=1), BUY_XP: média 0.0000 (n=21), ITEM: média 0.0000 (n=4), MOVE_BENCH: média 0.0000 (n=2), MOVE_BOARD: média 0.0000 (n=70), PASS: média 0.0000 (n=13)
| Jogador 4 | 94 | 0 | 0 | 19 | 0 | 12 | 60 | 0.0000 | 0 | 39 |
- Jogador 4 — ações por estratégia: None::BUY_XP: 19, None::ITEM: 3, None::MOVE_BENCH: 1, None::MOVE_BOARD: 59, None::PASS: 12
- Jogador 4 — recompensas por ação: BUY_XP: média 0.0000 (n=19), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=1), MOVE_BOARD: média 0.0000 (n=59), PASS: média 0.0000 (n=12)
| Jogador 5 | 81 | 0 | 0 | 14 | 0 | 12 | 52 | 0.0000 | 0 | 31 |
- Jogador 5 — ações por estratégia: None::BUY_XP: 14, None::ITEM: 3, None::MOVE_BENCH: 1, None::MOVE_BOARD: 51, None::PASS: 12
- Jogador 5 — recompensas por ação: BUY_XP: média 0.0000 (n=14), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=1), MOVE_BOARD: média 0.0000 (n=51), PASS: média 0.0000 (n=12)
| Jogador 6 | 75 | 0 | 0 | 9 | 0 | 16 | 50 | 0.0000 | 0 | 40 |
- Jogador 6 — ações por estratégia: None::BUY_XP: 9, None::MOVE_BENCH: 1, None::MOVE_BOARD: 49, None::PASS: 16
- Jogador 6 — recompensas por ação: BUY_XP: média 0.0000 (n=9), MOVE_BENCH: média 0.0000 (n=1), MOVE_BOARD: média 0.0000 (n=49), PASS: média 0.0000 (n=16)
| Jogador 7 | 110 | 1 | 0 | 28 | 0 | 10 | 67 | 0.0000 | 0 | 42 |
- Jogador 7 — ações por estratégia: None::BUY: 1, None::BUY_XP: 28, None::ITEM: 4, None::MOVE_BENCH: 2, None::MOVE_BOARD: 65, None::PASS: 10
- Jogador 7 — recompensas por ação: BUY: média 0.0000 (n=1), BUY_XP: média 0.0000 (n=28), ITEM: média 0.0000 (n=4), MOVE_BENCH: média 0.0000 (n=2), MOVE_BOARD: média 0.0000 (n=65), PASS: média 0.0000 (n=10)
| Jogador 8 | 86 | 0 | 0 | 17 | 0 | 12 | 54 | 0.0000 | 0 | 35 |
- Jogador 8 — ações por estratégia: None::BUY_XP: 17, None::ITEM: 3, None::MOVE_BENCH: 1, None::MOVE_BOARD: 53, None::PASS: 12
- Jogador 8 — recompensas por ação: BUY_XP: média 0.0000 (n=17), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=1), MOVE_BOARD: média 0.0000 (n=53), PASS: média 0.0000 (n=12)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 16:09:34 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 16:09:36 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 16:09:41 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 16:09:42 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 16:09:43 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 16:09:44 | PASSOU TURNO | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 16:09:49 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 16:09:50 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 16:09:51 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 16:09:57 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 16:09:58 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 16:09:59 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 16:10:00 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 16:10:05 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 16:10:06 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 16:10:07 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 16:10:09 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 16:10:13 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 16:10:15 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 16:10:16 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 16:10:17 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 16:10:19 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 16:10:23 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 16:10:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 16:10:26 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 16:10:32 | BUY XP | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 16:10:34 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 16:10:36 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 16:10:37 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 16:10:42 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 16:10:44 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 16:10:46 | PASSOU TURNO | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 16:10:55 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 16:10:57 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 16:10:58 | PASSOU TURNO | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 16:11:06 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 16:11:08 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 16:11:10 | PASSOU TURNO | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 16:11:20 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 16:11:22 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 16:11:24 | PASSOU TURNO | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 16:11:30 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 16:11:33 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 16:11:34 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 16:11:42 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 16:11:46 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 16:11:54 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 16:11:56 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 16:11:58 | PASSOU TURNO | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 16:12:06 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 16:12:08 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 16:12:19 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 16:12:21 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 16:12:24 | PASSOU TURNO | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 16:12:32 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 16:12:34 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 16:12:46 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 16:12:49 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 16:13:01 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 16:13:04 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 16:13:07 | PASSOU TURNO | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 16:13:17 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 16:13:20 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 16:13:30 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 16:13:33 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 16:13:48 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 16:13:51 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 16:14:02 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 16:14:05 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 16:14:16 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 16:14:20 | BUY XP | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 16:14:31 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 16:14:35 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 16:14:47 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 180 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 16:14:51 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 180 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 16:15:04 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 16:15:08 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 16:15:23 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 203 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 16:15:44 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 16:15:49 | BUY XP | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 16:16:04 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 16:16:08 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 16:16:24 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 16:16:28 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 16:16:44 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Rubrivirim (i:2.0) (tabuleiro slot 15) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 16:16:48 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 16:17:05 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 16:17:09 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 16:17:26 | MOVE Board -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 16:17:31 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 16:17:48 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 275 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 16:18:13 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 16:18:18 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 2 | ? | 16:09:34 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 16:09:36 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 16:09:41 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 16:09:42 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 16:09:43 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 16:09:49 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 16:09:50 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 16:09:51 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 16:09:52 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 16:09:57 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 16:09:58 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 16:09:59 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 16:10:05 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 16:10:06 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 16:10:07 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 16:10:13 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 16:10:15 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 16:10:16 | PASSOU TURNO | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 16:10:23 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 16:10:25 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 16:10:26 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 16:10:32 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 16:10:34 | BUY XP | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 16:10:36 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 16:10:37 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 16:10:42 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 16:10:44 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 16:10:46 | PASSOU TURNO | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 16:10:55 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 16:10:57 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 16:10:58 | PASSOU TURNO | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 16:11:06 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 49 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 16:11:08 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 49 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 16:11:10 | PASSOU TURNO | None | — | 49 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 16:11:20 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 60 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 16:11:22 | BUY XP | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 16:11:24 | BUY XP | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 16:11:30 | BUY XP | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 16:11:33 | BUY XP | None | — | 57 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 16:11:34 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 57 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 16:11:42 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 16:11:46 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 16:11:54 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 16:11:56 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 16:11:58 | PASSOU TURNO | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 16:12:06 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 16:12:08 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 16:12:19 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 16:12:21 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 16:12:24 | PASSOU TURNO | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 16:12:32 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 16:12:34 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 16:12:46 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 16:12:49 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 16:13:01 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 16:13:04 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 16:13:07 | PASSOU TURNO | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 16:13:17 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 16:13:20 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 16:13:30 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 16:13:33 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 16:13:48 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 16:13:51 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 16:14:02 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 16:14:05 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 16:14:16 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 16:14:20 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 16:14:31 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 226 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 16:14:35 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 226 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 16:09:34 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 16:09:36 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 16:09:41 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 16:09:42 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 16:09:49 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 16:09:50 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 16:09:51 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 16:09:52 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 16:09:57 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 16:09:58 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 16:09:59 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 16:10:05 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 16:10:06 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 16:10:07 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 16:10:09 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 16:10:13 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 16:10:15 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 16:10:16 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 16:10:17 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 16:10:19 | PASSOU TURNO | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 16:10:23 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 16:10:25 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 16:10:26 | PASSOU TURNO | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 16:10:32 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 16:10:34 | MOVE Bench -> Board: Rengar (i:6.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 16:10:36 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 16:10:37 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 16:10:42 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 16:10:44 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 16:10:46 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Rengar (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 16:10:47 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Rengar (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 16:10:55 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 16:10:57 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 16:10:58 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 16:11:00 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 16:11:06 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 16:11:08 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 16:11:10 | PASSOU TURNO | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 16:11:20 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 16:11:22 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 16:11:24 | PASSOU TURNO | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 16:11:30 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 16:11:33 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 16:11:34 | PASSOU TURNO | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 16:11:42 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 16:11:46 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 16:11:54 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 16:11:56 | BUY XP | None | — | 38 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 16:11:58 | BUY XP | None | — | 34 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 16:12:06 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 16:12:08 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 16:12:19 | BUY XP | None | — | 49 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 16:12:21 | BUY XP | None | — | 45 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 16:12:24 | BUY XP | None | — | 41 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 16:12:32 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 16:12:34 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 16:12:46 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 16:12:49 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 16:13:01 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 16:13:04 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 16:13:07 | PASSOU TURNO | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 16:13:17 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 16:13:20 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 16:13:30 | BUY XP | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 16:13:33 | BUY XP | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 16:13:48 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 100 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 16:13:51 | BUY XP | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 16:14:02 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 16:14:05 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 16:14:16 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 16:14:20 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 16:14:31 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 16:14:35 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 16:14:47 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 16:14:51 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 16:15:04 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 16:15:08 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 16:15:23 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 16:15:44 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 16:15:49 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 16:16:04 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 16:16:08 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 16:16:24 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 16:16:28 | BUY XP | None | — | 211 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 16:16:44 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Akali (i:2.0) (tabuleiro slot 0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 16:16:48 | BUY XP | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 16:17:05 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 16:17:09 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 16:17:26 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 16:17:31 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 16:17:48 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-4 | 16:18:13 | BUY XP | None | — | 259 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-4 | 16:18:18 | BUY XP | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 16:18:35 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 16:18:40 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 16:19:06 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 280 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 16:19:11 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 280 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 16:19:38 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 16:19:42 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 16:20:06 | EQUIP_FROM_INVENTORY: TFT_Item_Deathblade -> Akali (i:2.0) (tabuleiro slot 13) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 16:20:10 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-2 | 16:20:36 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 313 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-2 | 16:20:41 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 313 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-3 | 16:21:08 | MOVE Board -> Board: Rengar (i:6.0) <-> Vazio | None | — | 325 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-4 | 16:21:55 | MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-4 | 16:22:00 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-5 | 16:22:29 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-5 | 16:22:34 | MOVE Board -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 16:09:34 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 16:09:36 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 16:09:41 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 16:09:49 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 16:09:50 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 16:09:51 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 16:09:52 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 16:09:57 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 16:09:58 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 16:09:59 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 16:10:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 16:10:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 16:10:07 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 16:10:13 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 16:10:15 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 16:10:16 | PASSOU TURNO | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 16:10:23 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 16:10:25 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 16:10:26 | BUY XP | None | — | 7 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 16:10:32 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 16:10:34 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 16:10:36 | PASSOU TURNO | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 16:10:42 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 16:10:44 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 16:10:46 | BUY XP | None | — | 6 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 16:10:47 | BUY XP | None | — | 2 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 16:10:55 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 16:10:57 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_RecurveBow -> Rakan (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 16:10:58 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Rakan (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 16:11:00 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 16:11:06 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 16:11:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 16:11:10 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 16:11:11 | PASSOU TURNO | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 16:11:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 16:11:22 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 16:11:24 | PASSOU TURNO | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 16:11:30 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 16:11:33 | BUY XP | None | — | 9 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 16:11:34 | BUY XP | None | — | 5 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 16:11:42 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 16:11:46 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 16:11:54 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 16:11:56 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 16:11:58 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 16:12:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 16:12:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 16:12:19 | BUY XP | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 16:12:21 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 16:12:24 | BUY XP | None | — | 27 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 16:12:32 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 16:12:34 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 16:12:46 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 16:12:49 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 16:13:01 | BUY XP | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 16:13:04 | BUY XP | None | — | 46 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 16:13:07 | BUY XP | None | — | 42 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 16:13:17 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 16:13:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 16:13:30 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 16:13:33 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 16:13:48 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 16:13:51 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 16:14:02 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 16:14:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 16:14:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 16:14:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 16:14:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 16:14:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 16:14:47 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 16:14:51 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 16:15:04 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 16:15:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 16:15:23 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 16:15:44 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 16:15:49 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 16:16:04 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 16:16:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 16:16:24 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 16:16:28 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 16:16:44 | EQUIP_FROM_INVENTORY: TFT_Item_Quicksilver -> Rakan (i:2.0) (tabuleiro slot 16) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 16:16:48 | BUY XP | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 16:17:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 16:17:09 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 16:17:26 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 16:17:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 16:17:48 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 16:18:13 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 16:18:18 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 16:18:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 16:18:40 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 16:09:34 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 16:09:36 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 16:09:41 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 16:09:42 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 16:09:43 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 16:09:49 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 16:09:50 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 16:09:51 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 16:09:52 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 16:09:57 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 16:09:58 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 16:09:59 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 16:10:05 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 16:10:06 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 16:10:07 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 16:10:09 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 16:10:13 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 16:10:15 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 16:10:16 | PASSOU TURNO | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 16:10:23 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 16:10:25 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_RecurveBow -> Yorick (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 16:10:26 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_GiantsBelt -> Yorick (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 16:10:32 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 16:10:34 | BUY XP | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 16:10:36 | BUY XP | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 16:10:37 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 16:10:42 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 16:10:44 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 16:10:46 | PASSOU TURNO | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 16:10:55 | BUY XP | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 16:10:57 | BUY XP | None | — | 21 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 16:10:58 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 21 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 16:11:00 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 21 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 16:11:06 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 16:11:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 16:11:10 | PASSOU TURNO | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 16:11:20 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 16:11:22 | BUY XP | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 16:11:24 | BUY XP | None | — | 27 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 16:11:30 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 16:11:33 | BUY XP | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 16:11:34 | BUY XP | None | — | 27 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 16:11:42 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 16:11:46 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 16:11:54 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 16:11:56 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 16:11:58 | PASSOU TURNO | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 16:12:06 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 16:12:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 16:12:19 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 16:12:21 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 16:12:24 | PASSOU TURNO | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 16:12:32 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 16:12:34 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 16:12:46 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Yorick (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 16:12:49 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 16:13:01 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 16:13:04 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 16:13:07 | PASSOU TURNO | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 16:13:17 | BUY XP | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 16:13:20 | BUY XP | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 16:13:30 | BUY XP | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 16:13:33 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 16:13:48 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 16:13:51 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 16:14:02 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 16:14:05 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 16:14:16 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 16:14:20 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 16:14:31 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 16:14:35 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 16:14:47 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 16:14:51 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 16:15:04 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 16:15:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 16:15:23 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 180 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 16:15:44 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 16:15:49 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 6 | ? | 16:09:34 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 16:09:36 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 16:09:41 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 16:09:42 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 16:09:43 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 16:09:49 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 16:09:50 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 16:09:51 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 16:09:52 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 16:09:57 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 16:09:58 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 16:09:59 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 16:10:05 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 16:10:06 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 16:10:07 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 16:10:13 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 16:10:15 | BUY XP | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 16:10:16 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 16:10:17 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 16:10:19 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 16:10:23 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 16:10:25 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 16:10:26 | PASSOU TURNO | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 16:10:32 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 16:10:34 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 16:10:36 | PASSOU TURNO | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 16:10:42 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 16:10:44 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 16:10:46 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 16:10:55 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 16:10:57 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 16:10:58 | PASSOU TURNO | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 16:11:06 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 16:11:08 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 16:11:10 | PASSOU TURNO | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 16:11:20 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 16:11:22 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 16:11:24 | PASSOU TURNO | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 16:11:30 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 16:11:33 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 16:11:34 | PASSOU TURNO | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 16:11:42 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 16:11:46 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 16:11:54 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 16:11:56 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 16:11:58 | PASSOU TURNO | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 16:12:06 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 16:12:08 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 16:12:19 | BUY XP | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 16:12:21 | BUY XP | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 16:12:24 | BUY XP | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 16:12:32 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 16:12:34 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 16:12:46 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 16:12:49 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 16:13:01 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 16:13:04 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 16:13:07 | PASSOU TURNO | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 16:13:17 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 16:13:20 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 16:13:30 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 16:13:33 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 16:13:48 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 16:13:51 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 16:14:02 | BUY XP | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 16:14:05 | BUY XP | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 16:14:16 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 167 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 16:14:20 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 167 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 16:14:31 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 16:14:35 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 16:14:47 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 16:14:51 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 16:09:34 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 16:09:36 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 16:09:41 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 16:09:42 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 16:09:43 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 16:09:49 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 16:09:50 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 16:09:51 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 16:09:52 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 16:09:57 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 16:09:58 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 16:09:59 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 16:10:05 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 16:10:06 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 16:10:07 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 16:10:09 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 16:10:13 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 16:10:15 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 16:10:16 | PASSOU TURNO | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 16:10:23 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 16:10:25 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 16:10:26 | BUY XP | None | — | 9 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 16:10:32 | COMPROU: Azuporã (Custo 4 \| i:8.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 16:10:34 | MOVE Bench -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 16:10:36 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Azuporã (i:8.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 16:10:37 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_GiantsBelt -> Azuporã (i:8.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 16:10:42 | BUY XP | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 16:10:44 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 16:10:46 | BUY XP | None | — | 8 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 16:10:47 | BUY XP | None | — | 4 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 16:10:55 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 16:10:57 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 16:10:58 | PASSOU TURNO | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 16:11:06 | BUY XP | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 16:11:08 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 16:11:10 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 16:11:11 | BUY XP | None | — | 8 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 16:11:20 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 16:11:22 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 16:11:24 | PASSOU TURNO | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 16:11:30 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 16:11:33 | BUY XP | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 16:11:34 | BUY XP | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 16:11:42 | BUY XP | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 16:11:46 | BUY XP | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 16:11:54 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 16:11:56 | BUY XP | None | — | 26 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 16:11:58 | BUY XP | None | — | 22 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 16:12:06 | BUY XP | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 16:12:08 | BUY XP | None | — | 24 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 16:12:11 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 24 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 16:12:19 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 16:12:21 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 16:12:24 | PASSOU TURNO | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 16:12:32 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 16:12:34 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 16:12:37 | PASSOU TURNO | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 16:12:46 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 59 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 16:12:49 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 59 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 16:13:01 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 16:13:04 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 16:13:07 | PASSOU TURNO | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 16:13:17 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 16:13:20 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 16:13:30 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 16:13:33 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 16:13:48 | BUY XP | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 16:13:51 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 16:14:02 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 16:14:05 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 16:14:16 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 16:14:20 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 16:14:31 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 16:14:35 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 16:14:47 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 16:14:51 | BUY XP | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 16:15:04 | BUY XP | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 16:15:08 | BUY XP | None | — | 167 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 16:15:23 | BUY XP | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 16:15:44 | BUY XP | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 16:15:49 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 16:16:04 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 16:16:08 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 16:16:24 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 16:16:28 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 16:16:44 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 16:16:48 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 16:17:05 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 16:17:09 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Akali (i:2.0) (tabuleiro slot 9) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 16:17:26 | BUY XP | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 16:17:31 | BUY XP | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 16:17:48 | BUY XP | None | — | 246 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 16:18:13 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 256 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 16:18:18 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 256 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 16:18:35 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 16:18:40 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 16:19:06 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 16:19:11 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 16:19:38 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 287 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 16:19:42 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 287 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 16:20:06 | MOVE Board -> Board: Akali (i:2.0) <-> Azuporã (i:8.0) | None | — | 299 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 16:20:10 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 299 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-2 | 16:20:36 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-2 | 16:20:41 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-3 | 16:21:08 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 320 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-4 | 16:21:55 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Azuporã (i:8.0) (tabuleiro slot 9) | None | — | 331 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-4 | 16:22:00 | MOVE Board -> Board: Azuporã (i:8.0) <-> Vazio | None | — | 331 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-5 | 16:22:29 | MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0) | None | — | 342 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-5 | 16:22:34 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 342 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 16:09:34 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 16:09:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 16:09:41 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 16:09:42 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 16:09:43 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 16:09:49 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 16:09:50 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 16:09:51 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 16:09:57 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 16:09:58 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 16:09:59 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 16:10:00 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 16:10:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 16:10:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 16:10:07 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 16:10:13 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 16:10:15 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 16:10:16 | PASSOU TURNO | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 16:10:23 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Rakan (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 16:10:25 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_TearOfTheGoddess -> Rakan (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 16:10:26 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 16:10:32 | BUY XP | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 16:10:34 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 16:10:36 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 16:10:37 | BUY XP | None | — | 6 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 16:10:42 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 16:10:44 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 16:10:46 | PASSOU TURNO | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 16:10:55 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 16:10:57 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 16:10:58 | PASSOU TURNO | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 16:11:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 16:11:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 16:11:10 | PASSOU TURNO | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 16:11:20 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Rakan (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 16:11:22 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 16:11:24 | BUY XP | None | — | 27 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 16:11:30 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 16:11:33 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 16:11:34 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 16:11:42 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 16:11:46 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 16:11:54 | BUY XP | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 16:11:56 | BUY XP | None | — | 47 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 16:11:58 | BUY XP | None | — | 43 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 16:12:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 16:12:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 16:12:11 | PASSOU TURNO | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 16:12:19 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 16:12:21 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 16:12:24 | PASSOU TURNO | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 16:12:32 | BUY XP | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 16:12:34 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 16:12:37 | BUY XP | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 16:12:46 | BUY XP | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 16:12:49 | BUY XP | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 16:13:01 | BUY XP | None | — | 74 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 16:13:04 | BUY XP | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 16:13:07 | BUY XP | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 16:13:17 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 16:13:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 16:13:30 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 16:13:33 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 16:13:48 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 16:13:51 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 16:14:02 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 16:14:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 16:14:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 16:14:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 16:14:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 16:14:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 16:14:47 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 16:14:51 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 16:15:04 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 16:15:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 16:15:23 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 16:15:44 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 16:15:49 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 16:16:04 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 16:16:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-6 | 16:16:24 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-6 | 16:16:28 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-7 | 16:16:44 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-7 | 16:16:48 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 16:17:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 16:17:09 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 219 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings de posição |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 37 | 37 | 185 | 37 | 34 | 96 | 0 | 43 |
| Jogador 2 | 26 | 26 | 130 | 26 | 22 | 72 | 0 | 38 |
| Jogador 3 | 45 | 45 | 225 | 45 | 43 | 111 | 0 | 46 |
| Jogador 4 | 38 | 38 | 190 | 38 | 34 | 94 | 0 | 39 |
| Jogador 5 | 30 | 30 | 150 | 30 | 22 | 81 | 0 | 31 |
| Jogador 6 | 27 | 27 | 135 | 27 | 23 | 75 | 0 | 40 |
| Jogador 7 | 45 | 45 | 225 | 45 | 45 | 110 | 0 | 42 |
| Jogador 8 | 34 | 34 | 170 | 34 | 28 | 86 | 0 | 35 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 96 | 96 | 96 | 0 | 95 | 0 | 96 | 96 | 96 | 1/0 |
| Jogador 2 | 72 | 72 | 72 | 0 | 72 | 0 | 72 | 72 | 72 | 0/0 |
| Jogador 3 | 111 | 111 | 111 | 0 | 107 | 0 | 111 | 111 | 111 | 1/0 |
| Jogador 4 | 94 | 94 | 94 | 0 | 91 | 0 | 94 | 94 | 94 | 0/0 |
| Jogador 5 | 81 | 81 | 81 | 0 | 78 | 0 | 81 | 81 | 81 | 0/0 |
| Jogador 6 | 75 | 75 | 75 | 0 | 75 | 0 | 75 | 75 | 75 | 0/0 |
| Jogador 7 | 110 | 110 | 110 | 0 | 106 | 0 | 110 | 110 | 110 | 1/0 |
| Jogador 8 | 86 | 86 | 86 | 0 | 83 | 0 | 86 | 86 | 86 | 0/0 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 15 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 22 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 24 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 30 | BUY_XP | UNKNOWN | 100.0 | 3 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 32 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 33 | PASS | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 37 | BUY_XP | UNKNOWN | 100.0 | 4 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 38 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 39 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 40 | PASS | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 42 | BUY_XP | UNKNOWN | 100.0 | 5 | 8 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 43 | BUY_XP | UNKNOWN | 100.0 | 5 | 4 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 44 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 0 | 0 | 4.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 45 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 0 | 0 | 4.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 46 | PASS | UNKNOWN | 100.0 | 5 | 0 | 0 | 4.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 48 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 49 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 50 | PASS | UNKNOWN | 100.0 | 5 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 52 | BUY_XP | UNKNOWN | 100.0 | 5 | 14 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 53 | BUY_XP | UNKNOWN | 100.0 | 5 | 10 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 54 | BUY_XP | UNKNOWN | 100.0 | 6 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 55 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 57 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 8 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 58 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 8 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 59 | PASS | UNKNOWN | 100.0 | 6 | 8 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 15 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 63 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 15 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 64 | PASS | UNKNOWN | 100.0 | 6 | 15 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 67 | MOVE_BOARD | UNKNOWN | 97.0 | 6 | 21 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 97.0 | 6 | 21 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 69 | PASS | UNKNOWN | 97.0 | 6 | 21 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 97.0 | 6 | 28 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 73 | MOVE_BOARD | UNKNOWN | 97.0 | 6 | 28 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 74 | PASS | UNKNOWN | 97.0 | 6 | 28 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 76 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 36 | 3 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 77 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 36 | 3 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 78 | PASS | UNKNOWN | 89.0 | 6 | 36 | 3 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 45 | 4 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 45 | 4 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 55 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 84 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 55 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 85 | PASS | UNKNOWN | 81.0 | 6 | 55 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 65 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 65 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 89 | PASS | UNKNOWN | 81.0 | 6 | 65 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 91 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 75 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 92 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 75 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 93 | PASS | UNKNOWN | 74.0 | 6 | 75 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 86 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 86 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 97 | PASS | UNKNOWN | 74.0 | 6 | 86 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 99 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 96 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 96 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 102 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 108 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 103 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 108 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 104 | PASS | UNKNOWN | 74.0 | 6 | 108 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 120 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 120 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 109 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 130 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 130 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 140 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 140 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 66.0 | 7 | 151 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 66.0 | 7 | 151 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 66.0 | 7 | 163 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 119 | BUY_XP | UNKNOWN | 66.0 | 7 | 163 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 66.0 | 7 | 170 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 66.0 | 7 | 170 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 180 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 125 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 180 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 127 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 191 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 128 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 191 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 130 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 203 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 132 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 214 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 133 | BUY_XP | UNKNOWN | 54.0 | 7 | 214 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 135 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 222 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 136 | MOVE_BOARD | UNKNOWN | 54.0 | 7 | 222 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 138 | MOVE_BOARD | UNKNOWN | 43.0 | 7 | 232 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 139 | MOVE_BOARD | UNKNOWN | 43.0 | 7 | 232 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 141 | EQUIP_FROM_INVENTORY | UNKNOWN | 43.0 | 7 | 242 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 142 | MOVE_BOARD | UNKNOWN | 43.0 | 7 | 242 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 144 | MOVE_BOARD | UNKNOWN | 30.0 | 7 | 253 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 145 | MOVE_BOARD | UNKNOWN | 30.0 | 7 | 253 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-3 | 147 | MOVE_BOARD | UNKNOWN | 16.0 | 7 | 264 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-3 | 148 | MOVE_BOARD | UNKNOWN | 16.0 | 7 | 264 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-4 | 150 | MOVE_BOARD | UNKNOWN | 3.0 | 7 | 275 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 152 | MOVE_BOARD | UNKNOWN | 3.0 | 7 | 286 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 153 | MOVE_BOARD | UNKNOWN | 3.0 | 7 | 286 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 22 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 25 | PASS | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 32 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 37 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 38 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 39 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 42 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 43 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 44 | PASS | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 48 | MOVE_BOARD | UNKNOWN | 93.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 49 | MOVE_BOARD | UNKNOWN | 93.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 50 | PASS | UNKNOWN | 93.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 52 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 53 | BUY_XP | UNKNOWN | 89.0 | 5 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 54 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 22 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 55 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 22 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 57 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 30 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 58 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 30 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 59 | PASS | UNKNOWN | 89.0 | 5 | 30 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 39 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 63 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 39 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 64 | PASS | UNKNOWN | 86.0 | 5 | 39 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 67 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 49 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 49 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 69 | PASS | UNKNOWN | 82.0 | 5 | 49 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 60 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 73 | BUY_XP | UNKNOWN | 82.0 | 5 | 60 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 74 | BUY_XP | UNKNOWN | 82.0 | 5 | 56 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 76 | BUY_XP | UNKNOWN | 75.0 | 6 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 77 | BUY_XP | UNKNOWN | 75.0 | 6 | 61 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 78 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 57 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 68.0 | 6 | 70 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 68.0 | 6 | 70 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 61.0 | 6 | 83 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 84 | MOVE_BOARD | UNKNOWN | 61.0 | 6 | 83 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 85 | PASS | UNKNOWN | 61.0 | 6 | 83 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 61.0 | 6 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 61.0 | 6 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 89 | PASS | UNKNOWN | 61.0 | 6 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 91 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 109 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 92 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 109 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 93 | PASS | UNKNOWN | 54.0 | 6 | 109 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 46.0 | 6 | 122 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 46.0 | 6 | 122 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 97 | PASS | UNKNOWN | 46.0 | 6 | 122 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 99 | MOVE_BOARD | UNKNOWN | 46.0 | 6 | 135 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 46.0 | 6 | 135 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 102 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 103 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 104 | PASS | UNKNOWN | 37.0 | 6 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 29.0 | 6 | 161 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 29.0 | 6 | 161 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 109 | MOVE_BOARD | UNKNOWN | 21.0 | 6 | 174 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 21.0 | 6 | 174 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 21.0 | 6 | 187 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 21.0 | 6 | 187 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 12.0 | 6 | 200 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 12.0 | 6 | 200 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 4.0 | 6 | 213 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 4.0 | 6 | 213 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 4.0 | 7 | 226 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 4.0 | 7 | 226 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 13 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 22 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 25 | PASS | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 32 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 37 | BUY_XP | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 38 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 39 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 40 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 42 | BUY_XP | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 43 | BUY_XP | UNKNOWN | 100.0 | 5 | 5 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 44 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 45 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 46 | PASS | UNKNOWN | 100.0 | 5 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 48 | MOVE_BOARD | UNKNOWN | 97.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 49 | MOVE_BOARD | UNKNOWN | 97.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 50 | PASS | UNKNOWN | 97.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 52 | BUY | UNKNOWN | 94.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +4c8a9a18-68d8-4672-a96d-bb09816257dc / -— |
| Jogador 3 | 2-4 | 53 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 54 | BUY_XP | UNKNOWN | 94.0 | 5 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 55 | BUY_XP | UNKNOWN | 94.0 | 5 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 57 | BUY_XP | UNKNOWN | 94.0 | 6 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 58 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 59 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 6 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 60 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 6 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 62 | BUY_XP | UNKNOWN | 94.0 | 6 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 63 | BUY_XP | UNKNOWN | 94.0 | 6 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 64 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 65 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 67 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 69 | PASS | UNKNOWN | 94.0 | 6 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 73 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 74 | PASS | UNKNOWN | 94.0 | 6 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 76 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 22 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 77 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 22 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 78 | PASS | UNKNOWN | 94.0 | 6 | 22 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 31 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 31 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 42 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 84 | BUY_XP | UNKNOWN | 94.0 | 6 | 42 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 85 | BUY_XP | UNKNOWN | 94.0 | 6 | 38 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 94.0 | 7 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 94.0 | 7 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 89 | PASS | UNKNOWN | 94.0 | 7 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 91 | BUY_XP | UNKNOWN | 87.0 | 7 | 53 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 92 | BUY_XP | UNKNOWN | 87.0 | 7 | 49 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 93 | BUY_XP | UNKNOWN | 87.0 | 7 | 45 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 51 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 51 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 97 | PASS | UNKNOWN | 87.0 | 7 | 51 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 99 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 61 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 61 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 102 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 73 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 103 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 73 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 104 | PASS | UNKNOWN | 87.0 | 7 | 73 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 85 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 85 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 109 | BUY_XP | UNKNOWN | 87.0 | 7 | 97 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 110 | BUY_XP | UNKNOWN | 87.0 | 7 | 93 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 100 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 113 | BUY_XP | UNKNOWN | 87.0 | 7 | 100 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 109 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 109 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 123 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 123 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 136 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 136 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 150 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 125 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 150 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 127 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 164 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 128 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 164 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 130 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 178 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 132 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 191 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 133 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 191 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 135 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 205 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 136 | MOVE_BOARD | UNKNOWN | 87.0 | 7 | 205 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 138 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 215 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 139 | BUY_XP | UNKNOWN | 75.0 | 8 | 215 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 141 | EQUIP_FROM_INVENTORY | UNKNOWN | 75.0 | 8 | 221 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 142 | BUY_XP | UNKNOWN | 75.0 | 8 | 221 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 144 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 228 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 145 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 228 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 147 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 240 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 148 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 240 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 150 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 252 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 152 | BUY_XP | UNKNOWN | 75.0 | 8 | 263 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 153 | BUY_XP | UNKNOWN | 75.0 | 8 | 259 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 155 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 267 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 156 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 267 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 158 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 280 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 159 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 280 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 161 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 292 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 162 | MOVE_BOARD | UNKNOWN | 75.0 | 8 | 292 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-2 | 164 | EQUIP_FROM_INVENTORY | UNKNOWN | 56.0 | 8 | 302 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-2 | 165 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 302 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-3 | 167 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 313 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-3 | 168 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 313 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-4 | 170 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 325 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-5 | 172 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 336 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-5 | 173 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 336 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-6 | 175 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 348 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-6 | 176 | MOVE_BOARD | UNKNOWN | 56.0 | 8 | 348 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 22 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 25 | PASS | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 32 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 37 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 38 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 39 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 42 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 43 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 44 | PASS | UNKNOWN | 96.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 48 | BUY_XP | UNKNOWN | 96.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 49 | BUY_XP | UNKNOWN | 96.0 | 5 | 15 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 50 | BUY_XP | UNKNOWN | 96.0 | 5 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 52 | MOVE_BOARD | UNKNOWN | 93.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 53 | MOVE_BOARD | UNKNOWN | 93.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 54 | PASS | UNKNOWN | 93.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 57 | BUY_XP | UNKNOWN | 93.0 | 5 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 58 | BUY_XP | UNKNOWN | 93.0 | 5 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 59 | BUY_XP | UNKNOWN | 93.0 | 6 | 10 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 60 | BUY_XP | UNKNOWN | 93.0 | 6 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 63 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 6 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 64 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 6 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 65 | BUY_XP | UNKNOWN | 89.0 | 6 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 67 | BUY_XP | UNKNOWN | 89.0 | 6 | 10 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 69 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 70 | PASS | UNKNOWN | 89.0 | 6 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 73 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 74 | PASS | UNKNOWN | 89.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 76 | BUY_XP | UNKNOWN | 81.0 | 6 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 77 | BUY_XP | UNKNOWN | 81.0 | 6 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 78 | BUY_XP | UNKNOWN | 81.0 | 6 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 84 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 85 | PASS | UNKNOWN | 81.0 | 7 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 89 | PASS | UNKNOWN | 81.0 | 7 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 91 | BUY_XP | UNKNOWN | 81.0 | 7 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 92 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 93 | BUY_XP | UNKNOWN | 81.0 | 7 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 36 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 36 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 97 | PASS | UNKNOWN | 81.0 | 7 | 36 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 99 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 45 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 81.0 | 7 | 45 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 102 | BUY_XP | UNKNOWN | 73.0 | 7 | 54 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 103 | BUY_XP | UNKNOWN | 73.0 | 7 | 50 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 104 | BUY_XP | UNKNOWN | 73.0 | 7 | 46 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 109 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 73 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 73 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 56.0 | 7 | 83 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 56.0 | 7 | 83 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 94 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 94 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 105 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 105 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 116 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 125 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 116 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 127 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 128 | MOVE_BOARD | UNKNOWN | 47.0 | 7 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 130 | MOVE_BOARD | UNKNOWN | 36.0 | 7 | 136 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 132 | MOVE_BOARD | UNKNOWN | 36.0 | 8 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 133 | MOVE_BOARD | UNKNOWN | 36.0 | 8 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 135 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 157 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 136 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 157 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 138 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 139 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 141 | EQUIP_FROM_INVENTORY | UNKNOWN | 24.0 | 8 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 142 | BUY_XP | UNKNOWN | 24.0 | 8 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 144 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 186 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 145 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 186 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 147 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 148 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 150 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 209 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 152 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 220 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 153 | MOVE_BOARD | UNKNOWN | 24.0 | 8 | 220 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 155 | MOVE_BOARD | UNKNOWN | 10.0 | 8 | 230 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 156 | MOVE_BOARD | UNKNOWN | 10.0 | 8 | 230 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 22 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 25 | PASS | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 32 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 37 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 38 | BUY_XP | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 39 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 40 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 42 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 43 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 44 | PASS | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 48 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 49 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 50 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 52 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 25 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 53 | BUY_XP | UNKNOWN | 100.0 | 5 | 25 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 54 | BUY_XP | UNKNOWN | 100.0 | 5 | 21 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 55 | BUY_XP | UNKNOWN | 100.0 | 5 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 57 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 58 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 59 | PASS | UNKNOWN | 100.0 | 5 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 62 | BUY_XP | UNKNOWN | 100.0 | 6 | 29 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 63 | BUY_XP | UNKNOWN | 100.0 | 6 | 25 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 64 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 21 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 65 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 21 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 67 | MOVE_BOARD | UNKNOWN | 96.0 | 6 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 96.0 | 6 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 69 | PASS | UNKNOWN | 96.0 | 6 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 96.0 | 6 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 73 | BUY_XP | UNKNOWN | 96.0 | 6 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 74 | BUY_XP | UNKNOWN | 96.0 | 6 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 76 | MOVE_BOARD | UNKNOWN | 89.0 | 6 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 77 | BUY_XP | UNKNOWN | 89.0 | 6 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 78 | BUY_XP | UNKNOWN | 89.0 | 6 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 82.0 | 6 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 82.0 | 6 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 44 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 84 | MOVE_BOARD | UNKNOWN | 74.0 | 6 | 44 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 85 | PASS | UNKNOWN | 74.0 | 6 | 44 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 74.0 | 7 | 54 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 74.0 | 7 | 54 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 89 | PASS | UNKNOWN | 74.0 | 7 | 54 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 91 | MOVE_BOARD | UNKNOWN | 74.0 | 7 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 92 | MOVE_BOARD | UNKNOWN | 74.0 | 7 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 93 | PASS | UNKNOWN | 74.0 | 7 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 67.0 | 7 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 67.0 | 7 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 97 | PASS | UNKNOWN | 67.0 | 7 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 99 | CRAFT_AND_EQUIP | UNKNOWN | 67.0 | 7 | 85 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 67.0 | 7 | 85 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 102 | MOVE_BOARD | UNKNOWN | 59.0 | 7 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 103 | MOVE_BOARD | UNKNOWN | 59.0 | 7 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 104 | PASS | UNKNOWN | 59.0 | 7 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 106 | BUY_XP | UNKNOWN | 59.0 | 7 | 107 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 107 | BUY_XP | UNKNOWN | 59.0 | 7 | 103 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 109 | BUY_XP | UNKNOWN | 50.0 | 7 | 109 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 50.0 | 7 | 105 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 50.0 | 7 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 50.0 | 7 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 41.0 | 7 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 41.0 | 7 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 32.0 | 7 | 137 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 32.0 | 7 | 137 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 32.0 | 7 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 32.0 | 7 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 32.0 | 7 | 159 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 125 | MOVE_BOARD | UNKNOWN | 32.0 | 7 | 159 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 127 | MOVE_BOARD | UNKNOWN | 20.0 | 7 | 169 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 128 | MOVE_BOARD | UNKNOWN | 20.0 | 7 | 169 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 130 | MOVE_BOARD | UNKNOWN | 9.0 | 7 | 180 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 132 | MOVE_BOARD | UNKNOWN | 9.0 | 7 | 191 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 133 | MOVE_BOARD | UNKNOWN | 9.0 | 7 | 191 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 22 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 25 | PASS | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 32 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 37 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 38 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 39 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 42 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 43 | BUY_XP | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 44 | BUY_XP | UNKNOWN | 97.0 | 5 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 45 | BUY_XP | UNKNOWN | 97.0 | 5 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 46 | MOVE_BOARD | UNKNOWN | 97.0 | 5 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 48 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 49 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 50 | PASS | UNKNOWN | 94.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 52 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 53 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 54 | PASS | UNKNOWN | 91.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 57 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 58 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 59 | PASS | UNKNOWN | 91.0 | 5 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 63 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 64 | PASS | UNKNOWN | 87.0 | 5 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 67 | MOVE_BOARD | UNKNOWN | 84.0 | 5 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 84.0 | 5 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 69 | PASS | UNKNOWN | 84.0 | 5 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 84.0 | 6 | 45 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 73 | MOVE_BOARD | UNKNOWN | 84.0 | 6 | 45 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 74 | PASS | UNKNOWN | 84.0 | 6 | 45 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 76 | MOVE_BOARD | UNKNOWN | 84.0 | 6 | 55 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 77 | MOVE_BOARD | UNKNOWN | 84.0 | 6 | 55 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 78 | PASS | UNKNOWN | 84.0 | 6 | 55 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 76.0 | 6 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 76.0 | 6 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 68.0 | 6 | 76 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 84 | MOVE_BOARD | UNKNOWN | 68.0 | 6 | 76 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 85 | PASS | UNKNOWN | 68.0 | 6 | 76 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 68.0 | 6 | 87 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 68.0 | 6 | 87 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 89 | PASS | UNKNOWN | 68.0 | 6 | 87 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 91 | BUY_XP | UNKNOWN | 61.0 | 6 | 98 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 92 | BUY_XP | UNKNOWN | 61.0 | 6 | 94 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 93 | BUY_XP | UNKNOWN | 61.0 | 6 | 90 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 97 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 97 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 97 | PASS | UNKNOWN | 53.0 | 6 | 97 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 99 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 108 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 108 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 102 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 120 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 103 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 120 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 104 | PASS | UNKNOWN | 44.0 | 6 | 120 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 133 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 133 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 109 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 144 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 144 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 154 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 154 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 115 | BUY_XP | UNKNOWN | 27.0 | 7 | 164 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 116 | BUY_XP | UNKNOWN | 27.0 | 7 | 160 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 18.0 | 7 | 167 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 18.0 | 7 | 167 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 18.0 | 7 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 18.0 | 7 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 7.0 | 7 | 189 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 125 | MOVE_BOARD | UNKNOWN | 7.0 | 7 | 189 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 22 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 25 | PASS | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 32 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 37 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 38 | BUY_XP | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 39 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 40 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 42 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 43 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 44 | PASS | UNKNOWN | 100.0 | 5 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 48 | BUY_XP | UNKNOWN | 100.0 | 5 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 49 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 50 | BUY_XP | UNKNOWN | 100.0 | 5 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 52 | BUY | UNKNOWN | 100.0 | 5 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +fb7c0635-9f86-4c1e-b354-37372f84d656 / -— |
| Jogador 7 | 2-4 | 53 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 54 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 55 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 57 | BUY_XP | UNKNOWN | 100.0 | 5 | 20 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 58 | BUY_XP | UNKNOWN | 100.0 | 5 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 59 | BUY_XP | UNKNOWN | 100.0 | 6 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 60 | BUY_XP | UNKNOWN | 100.0 | 6 | 8 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 63 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 64 | PASS | UNKNOWN | 100.0 | 6 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 67 | BUY_XP | UNKNOWN | 100.0 | 6 | 20 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 68 | BUY_XP | UNKNOWN | 100.0 | 6 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 69 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 70 | BUY_XP | UNKNOWN | 100.0 | 6 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 72 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 15 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 73 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 15 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 74 | PASS | UNKNOWN | 100.0 | 6 | 15 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 76 | MOVE_BOARD | UNKNOWN | 100.0 | 6 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 77 | BUY_XP | UNKNOWN | 100.0 | 6 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 78 | BUY_XP | UNKNOWN | 100.0 | 6 | 21 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 80 | BUY_XP | UNKNOWN | 100.0 | 7 | 27 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 81 | BUY_XP | UNKNOWN | 100.0 | 7 | 23 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 83 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 30 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 84 | BUY_XP | UNKNOWN | 100.0 | 7 | 30 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 85 | BUY_XP | UNKNOWN | 100.0 | 7 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 87 | BUY_XP | UNKNOWN | 100.0 | 7 | 32 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 88 | BUY_XP | UNKNOWN | 100.0 | 7 | 28 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 89 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 24 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 91 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 35 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 92 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 35 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 93 | PASS | UNKNOWN | 100.0 | 7 | 35 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 95 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 47 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 47 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 97 | PASS | UNKNOWN | 100.0 | 7 | 47 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 99 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 59 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 100 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 59 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 102 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 103 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 104 | PASS | UNKNOWN | 100.0 | 7 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 109 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 101 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 101 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 112 | BUY_XP | UNKNOWN | 100.0 | 7 | 114 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 110 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 124 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 124 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 138 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 100.0 | 7 | 138 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 151 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 151 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 165 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 125 | BUY_XP | UNKNOWN | 100.0 | 8 | 165 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 127 | BUY_XP | UNKNOWN | 100.0 | 8 | 175 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 128 | BUY_XP | UNKNOWN | 100.0 | 8 | 171 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 130 | BUY_XP | UNKNOWN | 100.0 | 8 | 181 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 132 | BUY_XP | UNKNOWN | 100.0 | 8 | 190 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 133 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 186 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 135 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 200 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 136 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 200 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 138 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 214 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 139 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 214 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 141 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 227 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 142 | MOVE_BOARD | UNKNOWN | 100.0 | 8 | 227 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 144 | MOVE_BOARD | UNKNOWN | 87.0 | 8 | 237 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 145 | EQUIP_FROM_INVENTORY | UNKNOWN | 87.0 | 8 | 237 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 147 | BUY_XP | UNKNOWN | 87.0 | 8 | 248 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 148 | BUY_XP | UNKNOWN | 87.0 | 8 | 244 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 150 | BUY_XP | UNKNOWN | 73.0 | 8 | 250 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 152 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 256 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 153 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 256 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 155 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 267 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 156 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 267 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 158 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 277 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 159 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 277 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 161 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 287 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 162 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 287 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 164 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 299 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 165 | MOVE_BOARD | UNKNOWN | 73.0 | 8 | 299 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 167 | MOVE_BOARD | UNKNOWN | 54.0 | 8 | 309 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 168 | MOVE_BOARD | UNKNOWN | 54.0 | 8 | 309 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 170 | MOVE_BOARD | UNKNOWN | 36.0 | 8 | 320 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 172 | EQUIP_FROM_INVENTORY | UNKNOWN | 36.0 | 9 | 331 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 173 | MOVE_BOARD | UNKNOWN | 36.0 | 9 | 331 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-6 | 175 | MOVE_BOARD | UNKNOWN | 18.0 | 9 | 342 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-6 | 176 | MOVE_BOARD | UNKNOWN | 18.0 | 9 | 342 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 22 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 24 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 30 | BUY_XP | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 32 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 33 | PASS | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 37 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 38 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 39 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 42 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 43 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 44 | PASS | UNKNOWN | 97.0 | 4 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 48 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 49 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 50 | BUY_XP | UNKNOWN | 94.0 | 4 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 52 | BUY_XP | UNKNOWN | 94.0 | 5 | 22 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 53 | BUY_XP | UNKNOWN | 94.0 | 5 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 54 | BUY_XP | UNKNOWN | 94.0 | 5 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 55 | BUY_XP | UNKNOWN | 94.0 | 5 | 10 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 57 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 58 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 59 | PASS | UNKNOWN | 94.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 63 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 64 | PASS | UNKNOWN | 90.0 | 6 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 67 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 68 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 69 | PASS | UNKNOWN | 90.0 | 6 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 6 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 73 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 74 | BUY_XP | UNKNOWN | 90.0 | 6 | 31 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 76 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 36 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 77 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 36 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 78 | PASS | UNKNOWN | 90.0 | 6 | 36 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 80 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 46 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 81 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 46 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 83 | BUY_XP | UNKNOWN | 83.0 | 6 | 55 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 84 | BUY_XP | UNKNOWN | 83.0 | 6 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 85 | BUY_XP | UNKNOWN | 83.0 | 6 | 47 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 87 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 88 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 89 | PASS | UNKNOWN | 83.0 | 6 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 91 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 92 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 93 | PASS | UNKNOWN | 83.0 | 6 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 95 | BUY_XP | UNKNOWN | 76.0 | 7 | 73 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 96 | MOVE_BOARD | UNKNOWN | 76.0 | 7 | 69 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 97 | BUY_XP | UNKNOWN | 76.0 | 7 | 69 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 99 | BUY_XP | UNKNOWN | 76.0 | 7 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 100 | BUY_XP | UNKNOWN | 76.0 | 7 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 102 | BUY_XP | UNKNOWN | 76.0 | 7 | 78 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 103 | BUY_XP | UNKNOWN | 76.0 | 7 | 74 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 104 | BUY_XP | UNKNOWN | 76.0 | 7 | 70 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 106 | MOVE_BOARD | UNKNOWN | 68.0 | 7 | 76 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 107 | MOVE_BOARD | UNKNOWN | 68.0 | 7 | 76 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 109 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 87 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 110 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 87 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 112 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 98 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 113 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 98 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 115 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 109 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 116 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 109 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 118 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 121 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 119 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 121 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 121 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 132 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 122 | MOVE_BOARD | UNKNOWN | 60.0 | 7 | 132 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 124 | MOVE_BOARD | UNKNOWN | 48.0 | 7 | 142 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 125 | MOVE_BOARD | UNKNOWN | 48.0 | 7 | 142 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 127 | MOVE_BOARD | UNKNOWN | 36.0 | 7 | 153 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 128 | MOVE_BOARD | UNKNOWN | 36.0 | 7 | 153 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 130 | MOVE_BOARD | UNKNOWN | 25.0 | 7 | 164 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 132 | MOVE_BOARD | UNKNOWN | 25.0 | 7 | 175 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 133 | MOVE_BOARD | UNKNOWN | 25.0 | 7 | 175 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 135 | MOVE_BOARD | UNKNOWN | 13.0 | 7 | 186 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 136 | MOVE_BOARD | UNKNOWN | 13.0 | 7 | 186 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 138 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 139 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 141 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 208 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 142 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 208 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 144 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 219 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 145 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 219 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 96 | 37 | 0 | 1 | 7 | 2 | 0 | 0 | 286 | 4.0 |
- Jogador 1 — gasto por ação: BUY: 1g, BUY_XP: 36g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 24g, stage 3: 0g, stage 4: 4g, stage 5: 4g, stage 6: 0g
| Jogador 2 | 72 | 24 | 0 | 0 | 4 | 2 | 0 | 0 | 226 | 2.0 |
- Jogador 2 — gasto por ação: BUY_XP: 24g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 2 — gasto por estágio: stage 1: 4g, stage 2: 4g, stage 3: 16g, stage 4: 0g, stage 5: 0g
| Jogador 3 | 111 | 87 | 0 | 3 | 19 | 2 | 0 | 0 | 348 | 8.0 |
- Jogador 3 — gasto por ação: BUY: 3g, BUY_XP: 84g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 3 — gasto por estágio: stage 1: 4g, stage 2: 35g, stage 3: 20g, stage 4: 12g, stage 5: 4g, stage 6: 12g, stage 7: 0g
| Jogador 4 | 94 | 76 | 0 | 6 | 15 | 4 | 0 | 0 | 230 | 2.0 |
- Jogador 4 — gasto por ação: BUY_XP: 76g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 4 — gasto por estágio: stage 1: 4g, stage 2: 36g, stage 3: 20g, stage 4: 12g, stage 5: 0g, stage 6: 4g
| Jogador 5 | 81 | 56 | 0 | 3 | 13 | 1 | 0 | 0 | 191 | 2.0 |
- Jogador 5 — gasto por ação: BUY_XP: 56g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 5 — gasto por estágio: stage 1: 4g, stage 2: 24g, stage 3: 16g, stage 4: 12g, stage 5: 0g
| Jogador 6 | 75 | 36 | 0 | 1 | 7 | 2 | 0 | 0 | 189 | 2.0 |
- Jogador 6 — gasto por ação: BUY_XP: 36g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 6 — gasto por estágio: stage 1: 4g, stage 2: 12g, stage 3: 12g, stage 4: 8g, stage 5: 0g
| Jogador 7 | 110 | 116 | 0 | 9 | 25 | 3 | 0 | 0 | 342 | 10.0 |
- Jogador 7 — gasto por ação: BUY: 4g, BUY_XP: 112g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 44g, stage 3: 32g, stage 4: 4g, stage 5: 20g, stage 6: 12g, stage 7: 0g
| Jogador 8 | 86 | 68 | 0 | 4 | 14 | 3 | 0 | 0 | 219 | 2.0 |
- Jogador 8 — gasto por ação: BUY_XP: 68g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 8 — gasto por estágio: stage 1: 4g, stage 2: 20g, stage 3: 24g, stage 4: 20g, stage 5: 0g, stage 6: 0g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 9 | 0 |
| Jogador 2 | 6 | 1 |
- Jogador 2 · 4-2 · step 104: PASS com 148g, HP 37, nível 6/8 (UNKNOWN).
| Jogador 3 | 21 | 0 |
| Jogador 4 | 19 | 0 |
| Jogador 5 | 14 | 0 |
| Jogador 6 | 9 | 0 |
| Jogador 7 | 28 | 0 |
| Jogador 8 | 17 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 96 | 37 | 32 | 27 | 0.0017 | -0.3175 | -0.0024 | 0.3456 | 0.0041 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0600 (1 ações), BUY_XP: Δ 0.0000 (9 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.1091 (2 ações), MOVE_BOARD: Δ 0.0001 (66 ações), PASS: Δ 0.0000 (17 ações)
| Jogador 2 | 72 | 25 | 28 | 19 | -0.0024 | -0.6983 | -0.0090 | 0.4395 | 0.0066 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY_XP: Δ -0.0067 (6 ações), MOVE_BENCH: Δ -0.0521 (1 ações), MOVE_BOARD: Δ -0.0017 (50 ações), PASS: Δ 0.0000 (15 ações)
| Jogador 3 | 111 | 40 | 31 | 40 | 0.0038 | -0.0410 | -0.0004 | 0.3710 | 0.0042 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0600 (1 ações), BUY_XP: Δ 0.0000 (21 ações), CRAFT_AND_EQUIP: Δ 0.0000 (2 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.2888 (2 ações), MOVE_BOARD: Δ -0.0013 (70 ações), PASS: Δ 0.0000 (13 ações)
| Jogador 4 | 94 | 30 | 30 | 34 | 0.0073 | -0.1509 | -0.0010 | 0.3326 | 0.0083 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY_XP: Δ 0.0000 (19 ações), CRAFT_AND_EQUIP: Δ 0.0903 (2 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.3437 (1 ações), MOVE_BOARD: Δ 0.0027 (59 ações), PASS: Δ 0.0000 (12 ações)
| Jogador 5 | 81 | 25 | 27 | 29 | 0.0042 | -0.1313 | 0.0003 | 0.2562 | 0.0039 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY_XP: Δ 0.0000 (14 ações), CRAFT_AND_EQUIP: Δ 0.0000 (3 ações), MOVE_BENCH: Δ 0.3417 (1 ações), MOVE_BOARD: Δ 0.0000 (51 ações), PASS: Δ 0.0000 (12 ações)
| Jogador 6 | 75 | 26 | 25 | 24 | 0.0013 | -0.7156 | -0.0087 | 0.4372 | 0.0100 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY_XP: Δ -0.0044 (9 ações), MOVE_BENCH: Δ -0.3359 (1 ações), MOVE_BOARD: Δ 0.0096 (49 ações), PASS: Δ 0.0000 (16 ações)
| Jogador 7 | 110 | 35 | 32 | 43 | 0.0042 | -0.0342 | -0.0005 | 0.4193 | 0.0047 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0600 (1 ações), BUY_XP: Δ 0.0000 (28 ações), CRAFT_AND_EQUIP: Δ 0.0000 (2 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.2825 (2 ações), MOVE_BOARD: Δ -0.0006 (65 ações), PASS: Δ 0.0000 (10 ações)
| Jogador 8 | 86 | 29 | 25 | 32 | -0.0013 | -0.1500 | -0.0026 | 0.2868 | 0.0013 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY_XP: Δ 0.0000 (17 ações), CRAFT_AND_EQUIP: Δ 0.0046 (3 ações), MOVE_BENCH: Δ 0.3437 (1 ações), MOVE_BOARD: Δ -0.0089 (53 ações), PASS: Δ 0.0000 (12 ações)
- Jogador 1 — rounds avaliados: 37; correlação estrutural/combate: -0.037; posicional/combate: 0.245.
- Jogador 1 — combate positive: score estrutural prévio -0.341
  score posicional prévio 0.377
- Jogador 1 — combate negative: score estrutural prévio -0.330
  score posicional prévio 0.280
- Jogador 2 — rounds avaliados: 26; correlação estrutural/combate: -0.189; posicional/combate: -0.555.
- Jogador 2 — combate positive: sem amostra estrutural prévia
- Jogador 2 — combate negative: score estrutural prévio -0.689
  score posicional prévio 0.515
- Jogador 3 — rounds avaliados: 45; correlação estrutural/combate: 0.085; posicional/combate: 0.205.
- Jogador 3 — combate positive: score estrutural prévio -0.032
  score posicional prévio 0.386
- Jogador 3 — combate negative: score estrutural prévio -0.109
  score posicional prévio 0.258
- Jogador 4 — rounds avaliados: 38; correlação estrutural/combate: -0.056; posicional/combate: -0.231.
- Jogador 4 — combate positive: score estrutural prévio -0.158
  score posicional prévio 0.299
- Jogador 4 — combate negative: score estrutural prévio -0.152
  score posicional prévio 0.411
- Jogador 5 — rounds avaliados: 30; correlação estrutural/combate: 0.057; posicional/combate: -0.007.
- Jogador 5 — combate positive: score estrutural prévio -0.168
  score posicional prévio 0.192
- Jogador 5 — combate negative: score estrutural prévio -0.172
  score posicional prévio 0.216
- Jogador 6 — rounds avaliados: 27; correlação estrutural/combate: 0.302; posicional/combate: 0.223.
- Jogador 6 — combate positive: score estrutural prévio -0.694
  score posicional prévio 0.414
- Jogador 6 — combate negative: score estrutural prévio -0.743
  score posicional prévio 0.363
- Jogador 7 — rounds avaliados: 45; correlação estrutural/combate: -0.152; posicional/combate: -0.033.
- Jogador 7 — combate positive: score estrutural prévio -0.035
  score posicional prévio 0.436
- Jogador 7 — combate negative: score estrutural prévio 0.032
  score posicional prévio 0.456
- Jogador 8 — rounds avaliados: 34; correlação estrutural/combate: 0.062; posicional/combate: 0.023.
- Jogador 8 — combate positive: score estrutural prévio -0.163
  score posicional prévio 0.264
- Jogador 8 — combate negative: score estrutural prévio -0.173
  score posicional prévio 0.251

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 132 | OK (132) | 1 | 0 | 0 | 14 | 1 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 1 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 2 | 97 | OK (97) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 2 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 2 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 3 | 156 | OK (156) | 4 | 0 | 0 | 10 | 4 | 1 |
- Jogador 3 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_Deathblade, TFT_Item_GuinsoosRageblade, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 131 | OK (131) | 3 | 0 | 0 | 10 | 3 | 1 |
- Jogador 4 — IDs equipados observados: TFT_Item_Quicksilver, TFT_Item_Redemption, TFT_Item_RunaansHurricane; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 110 | OK (110) | 3 | 0 | 0 | 8 | 3 | 0 |
- Jogador 5 — IDs equipados observados: TFT_Item_JeweledGauntlet, TFT_Item_MadredsBloodrazor, TFT_Item_PowerGauntlet; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 6 | 101 | OK (101) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 6 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 6 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 7 | 154 | OK (154) | 4 | 0 | 0 | 10 | 4 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_NightHarvester, TFT_Item_SpectralGauntlet, TFT_Item_StatikkShiv; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 119 | OK (119) | 3 | 0 | 1 | 8 | 3 | 1 |
- Jogador 8 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_JeweledGauntlet, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.109 | 0.000 |
| Jogador 1 | 1-2 | 5 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.164 | 0.000 |
| Jogador 1 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 3 → 6 | 0 | 3 → 3 | 0.129 | 0.000 |
| Jogador 1 | 1-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 6 → 6 | 4 | 3 → 4 | -0.095 | 0.000 |
| Jogador 1 | 2-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 6 → 8 | 4 | 4 → 5 | 0.134 | 0.496 |
| Jogador 1 | 2-2 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 8 → 7 | 8 | 5 → 5 | -0.070 | 0.413 |
| Jogador 1 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 7 → 14 | 0 | 5 → 5 | 0.123 | 0.620 |
| Jogador 1 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 14 → 8 | 12 | 5 → 6 | 0.013 | 0.000 |
| Jogador 1 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 8 → 15 | 0 | 6 → 6 | -0.132 | 0.620 |
| Jogador 1 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 15 → 21 | 0 | 6 → 6 | 0.081 | -0.549 |
| Jogador 1 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 21 → 28 | 0 | 6 → 6 | -0.178 | 0.000 |
| Jogador 1 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 28 → 36 | 0 | 6 → 6 | 0.178 | -0.647 |
| Jogador 1 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 36 → 45 | 0 | 6 → 6 | -0.086 | -0.647 |
| Jogador 1 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 45 → 55 | 0 | 6 → 6 | 0.142 | 0.921 |
| Jogador 1 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 55 → 65 | 0 | 6 → 6 | -0.204 | 0.000 |
| Jogador 1 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 65 → 75 | 0 | 6 → 6 | 0.087 | -0.609 |
| Jogador 1 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 75 → 86 | 0 | 6 → 6 | -0.077 | 0.664 |
| Jogador 1 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 86 → 96 | 0 | 6 → 6 | 0.224 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 96 → 108 | 0 | 6 → 6 | -0.176 | 0.939 |
| Jogador 1 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 108 → 120 | 0 | 6 → 6 | 0.126 | 0.666 |
| Jogador 1 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 120 → 130 | 0 | 6 → 6 | -0.298 | -0.829 |
| Jogador 1 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 130 → 140 | 0 | 6 → 6 | 0.132 | 0.000 |
| Jogador 1 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 140 → 151 | 0 | 6 → 7 | 0.019 | 0.939 |
| Jogador 1 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 151 → 163 | 0 | 7 → 7 | -0.174 | 0.939 |
| Jogador 1 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 163 → 170 | 4 | 7 → 7 | 0.183 | 0.000 |
| Jogador 1 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 170 → 180 | 0 | 7 → 7 | -0.088 | -0.921 |
| Jogador 1 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 180 → 191 | 0 | 7 → 7 | 0.198 | 0.978 |
| Jogador 1 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 191 → 203 | 0 | 7 → 7 | -0.233 | 0.950 |
| Jogador 1 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 203 → 214 | 0 | 7 → 7 | 0.128 | 0.000 |
| Jogador 1 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 214 → 222 | 4 | 7 → 7 | 0.073 | 0.950 |
| Jogador 1 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 222 → 232 | 0 | 7 → 7 | -0.188 | -0.875 |
| Jogador 1 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 232 → 242 | 0 | 7 → 7 | 0.230 | 0.000 |
| Jogador 1 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 242 → 253 | 0 | 7 → 7 | -0.128 | -0.917 |
| Jogador 1 | 6-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 253 → 264 | 0 | 7 → 7 | 0.060 | -0.944 |
| Jogador 1 | 6-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 264 → 275 | 0 | 7 → 7 | 0.039 | -0.917 |
| Jogador 1 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 275 → 286 | 0 | 7 → 7 | -0.174 | 0.000 |
| Jogador 1 | 6-5 | 3 | -4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 0% | 286 → 286 | 0 | 7 → 7 | 0.058 | -0.917 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 1; mudanças de composição: 0; posicionamento melhorou em 37 ações e piorou em 33.
- Jogador 1 — estado final: ouro 286, nível 7, vida 3.0, colocação 4.
| Jogador 2 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.155 | 0.000 |
| Jogador 2 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.158 | 0.000 |
| Jogador 2 | 1-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | -0.159 | 0.000 |
| Jogador 2 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | 0.124 | 0.000 |
| Jogador 2 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 12 | 0 | 4 → 4 | 0.013 | -0.562 |
| Jogador 2 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 19 | 0 | 4 → 4 | 0.063 | -0.590 |
| Jogador 2 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 19 → 26 | 0 | 4 → 5 | -0.170 | -0.590 |
| Jogador 2 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 26 → 30 | 4 | 5 → 5 | 0.081 | 0.000 |
| Jogador 2 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 30 → 39 | 0 | 5 → 5 | 0.008 | -0.562 |
| Jogador 2 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 39 → 49 | 0 | 5 → 5 | 0.028 | -0.590 |
| Jogador 2 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 49 → 60 | 0 | 5 → 5 | -0.084 | 0.000 |
| Jogador 2 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 60 → 65 | 8 | 5 → 6 | 0.100 | -0.621 |
| Jogador 2 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 65 → 70 | 8 | 6 → 6 | -0.008 | -0.621 |
| Jogador 2 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 70 → 83 | 0 | 6 → 6 | -0.082 | -0.829 |
| Jogador 2 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 83 → 96 | 0 | 6 → 6 | -0.124 | 0.000 |
| Jogador 2 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 96 → 109 | 0 | 6 → 6 | 0.200 | -0.621 |
| Jogador 2 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 109 → 122 | 0 | 6 → 6 | -0.063 | -0.647 |
| Jogador 2 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 122 → 135 | 0 | 6 → 6 | -0.034 | 0.000 |
| Jogador 2 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 135 → 148 | 0 | 6 → 6 | 0.056 | -0.879 |
| Jogador 2 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 148 → 161 | 0 | 6 → 6 | 0.076 | -0.634 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 161 → 174 | 0 | 6 → 6 | -0.065 | -0.846 |
| Jogador 2 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 174 → 187 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 187 → 200 | 0 | 6 → 6 | 0.018 | -0.879 |
| Jogador 2 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 200 → 213 | 0 | 6 → 6 | -0.045 | -0.846 |
| Jogador 2 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 213 → 226 | 0 | 6 → 7 | -0.071 | 0.000 |
| Jogador 2 | 5-1 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 226 → 226 | 0 | 7 → 7 | 0.143 | -0.892 |
- Jogador 2 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 26 ações e piorou em 31.
- Jogador 2 — estado final: ouro 226, nível 7, vida 4.0, colocação 8.
| Jogador 3 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.111 | 0.000 |
| Jogador 3 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.135 | 0.000 |
| Jogador 3 | 1-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | 0.053 | 0.000 |
| Jogador 3 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | 0.015 | 0.000 |
| Jogador 3 | 2-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 9 | 4 | 4 → 5 | 0.008 | 0.468 |
| Jogador 3 | 2-2 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 9 → 6 | 8 | 5 → 5 | -0.098 | -0.375 |
| Jogador 3 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 6 → 12 | 0 | 5 → 5 | 0.157 | -0.562 |
| Jogador 3 | 2-4 | 5 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 12 → 7 | 11 | 5 → 6 | 0.035 | 0.000 |
| Jogador 3 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 7 → 9 | 4 | 6 → 6 | -0.012 | 0.496 |
| Jogador 3 | 2-6 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 9 → 8 | 8 | 6 → 6 | -0.023 | 0.496 |
| Jogador 3 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 8 → 14 | 0 | 6 → 6 | -0.008 | 0.000 |
| Jogador 3 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 14 → 22 | 0 | 6 → 6 | 0.017 | 0.691 |
| Jogador 3 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 22 → 31 | 0 | 6 → 6 | -0.014 | 0.691 |
| Jogador 3 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 31 → 42 | 0 | 6 → 6 | -0.120 | 0.921 |
| Jogador 3 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 42 → 44 | 8 | 6 → 7 | 0.084 | 0.000 |
| Jogador 3 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 44 → 53 | 0 | 7 → 7 | -0.110 | -0.609 |
| Jogador 3 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 53 → 51 | 12 | 7 → 7 | 0.000 | 0.691 |
| Jogador 3 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 51 → 61 | 0 | 7 → 7 | 0.118 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 61 → 73 | 0 | 7 → 7 | 0.072 | 0.939 |
| Jogador 3 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 73 → 85 | 0 | 7 → 7 | -0.063 | 0.666 |
| Jogador 3 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 85 → 97 | 0 | 7 → 7 | 0.069 | 0.939 |
| Jogador 3 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 97 → 100 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 100 → 109 | 4 | 7 → 7 | -0.073 | 0.939 |
| Jogador 3 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 109 → 123 | 0 | 7 → 7 | -0.028 | 0.939 |
| Jogador 3 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 123 → 136 | 0 | 7 → 7 | 0.045 | 0.000 |
| Jogador 3 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 136 → 150 | 0 | 7 → 7 | 0.024 | 0.978 |
| Jogador 3 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 150 → 164 | 0 | 7 → 7 | -0.010 | 0.978 |
| Jogador 3 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 164 → 178 | 0 | 7 → 7 | -0.009 | 0.950 |
| Jogador 3 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 178 → 191 | 0 | 7 → 7 | -0.021 | 0.000 |
| Jogador 3 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 191 → 205 | 0 | 7 → 7 | -0.132 | 0.978 |
| Jogador 3 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 205 → 215 | 0 | 7 → 8 | 0.032 | -0.888 |
| Jogador 3 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 215 → 221 | 4 | 8 → 8 | 0.096 | 0.000 |
| Jogador 3 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 221 → 228 | 4 | 8 → 8 | 0.000 | 0.954 |
| Jogador 3 | 6-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 228 → 240 | 0 | 8 → 8 | -0.147 | 0.954 |
| Jogador 3 | 6-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 240 → 252 | 0 | 8 → 8 | 0.167 | 0.978 |
| Jogador 3 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 252 → 263 | 0 | 8 → 8 | -0.014 | 0.000 |
| Jogador 3 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 263 → 267 | 8 | 8 → 8 | 0.000 | 0.995 |
| Jogador 3 | 6-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 267 → 280 | 0 | 8 → 8 | 0.016 | 0.995 |
| Jogador 3 | 6-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 280 → 292 | 0 | 8 → 8 | -0.009 | 0.000 |
| Jogador 3 | 7-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 292 → 302 | 0 | 8 → 8 | -0.014 | -0.933 |
| Jogador 3 | 7-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 302 → 313 | 0 | 8 → 8 | 0.007 | 1.019 |
| Jogador 3 | 7-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 313 → 325 | 0 | 8 → 8 | -0.139 | 0.982 |
| Jogador 3 | 7-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 325 → 336 | 0 | 8 → 8 | 0.042 | 0.000 |
| Jogador 3 | 7-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 336 → 348 | 0 | 8 → 8 | 0.005 | 0.982 |
| Jogador 3 | 7-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 348 → 349 | 0 | 8 → 8 | 0.104 | 1.019 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 1; mudanças de composição: 0; posicionamento melhorou em 40 ações e piorou em 31.
- Jogador 3 — estado final: ouro 349, nível 8, vida 56.0, colocação 1.
| Jogador 4 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.111 | 0.000 |
| Jogador 4 | 1-2 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.000 | 0.000 |
| Jogador 4 | 1-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | -0.134 | 0.000 |
| Jogador 4 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | 0.021 | 0.000 |
| Jogador 4 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 12 | 0 | 4 → 4 | 0.132 | -0.590 |
| Jogador 4 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 19 | 0 | 4 → 4 | -0.108 | 0.585 |
| Jogador 4 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 19 → 12 | 12 | 4 → 5 | 0.000 | -0.562 |
| Jogador 4 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 18 | 0 | 5 → 5 | 0.010 | 0.000 |
| Jogador 4 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 18 → 8 | 16 | 5 → 6 | 0.000 | -0.462 |
| Jogador 4 | 2-6 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 8 → 10 | 4 | 6 → 6 | 0.106 | 0.458 |
| Jogador 4 | 2-7 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 10 → 11 | 4 | 6 → 6 | -0.106 | 0.000 |
| Jogador 4 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 6 → 6 | 0.042 | -0.647 |
| Jogador 4 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 11 | 12 | 6 → 7 | 0.000 | 0.664 |
| Jogador 4 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 19 | 0 | 7 → 7 | -0.130 | 0.885 |
| Jogador 4 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 19 → 26 | 0 | 7 → 7 | 0.028 | 0.000 |
| Jogador 4 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 26 → 35 | 0 | 7 → 7 | 0.174 | 0.651 |
| Jogador 4 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 35 → 36 | 8 | 7 → 7 | -0.187 | 0.651 |
| Jogador 4 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 36 → 45 | 0 | 7 → 7 | 0.042 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 45 → 54 | 0 | 7 → 7 | 0.037 | -0.829 |
| Jogador 4 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 54 → 52 | 12 | 7 → 7 | 0.000 | -0.622 |
| Jogador 4 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 52 → 63 | 0 | 7 → 7 | 0.139 | 0.888 |
| Jogador 4 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 73 | 0 | 7 → 7 | -0.213 | 0.000 |
| Jogador 4 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 73 → 83 | 0 | 7 → 7 | 0.093 | -0.879 |
| Jogador 4 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 83 → 94 | 0 | 7 → 7 | -0.130 | -0.879 |
| Jogador 4 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 94 → 105 | 0 | 7 → 7 | 0.037 | 0.000 |
| Jogador 4 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 105 → 116 | 0 | 7 → 7 | 0.037 | 0.950 |
| Jogador 4 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 116 → 126 | 0 | 7 → 7 | -0.056 | 0.000 |
| Jogador 4 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 126 → 136 | 0 | 7 → 7 | 0.247 | -0.892 |
| Jogador 4 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 136 → 146 | 0 | 7 → 8 | -0.232 | 0.000 |
| Jogador 4 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 146 → 157 | 0 | 8 → 8 | 0.173 | -0.921 |
| Jogador 4 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 157 → 168 | 0 | 8 → 8 | -0.229 | 0.933 |
| Jogador 4 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 168 → 178 | 0 | 8 → 8 | 0.056 | 0.000 |
| Jogador 4 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 178 → 186 | 4 | 8 → 8 | 0.000 | 0.971 |
| Jogador 4 | 6-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 186 → 197 | 0 | 8 → 8 | 0.154 | 0.000 |
| Jogador 4 | 6-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 197 → 209 | 0 | 8 → 8 | -0.136 | 0.971 |
| Jogador 4 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 209 → 220 | 0 | 8 → 8 | -0.194 | 0.000 |
| Jogador 4 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 220 → 230 | 0 | 8 → 8 | 0.269 | -0.944 |
| Jogador 4 | 6-6 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 230 → 230 | 0 | 8 → 8 | -0.193 | -0.944 |
- Jogador 4 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 30 ações e piorou em 31.
- Jogador 4 — estado final: ouro 230, nível 8, vida 10.0, colocação 3.
| Jogador 5 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.111 | 0.000 |
| Jogador 5 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.102 | 0.000 |
| Jogador 5 | 1-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | 0.065 | 0.000 |
| Jogador 5 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | -0.102 | 0.000 |
| Jogador 5 | 2-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 9 | 4 | 4 → 5 | -0.008 | 0.468 |
| Jogador 5 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 9 → 17 | 0 | 5 → 5 | -0.014 | 0.573 |
| Jogador 5 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 25 | 0 | 5 → 5 | -0.010 | 0.585 |
| Jogador 5 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 25 → 20 | 12 | 5 → 5 | 0.126 | 0.000 |
| Jogador 5 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 20 → 29 | 0 | 5 → 6 | -0.136 | 0.585 |
| Jogador 5 | 2-6 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 29 → 28 | 8 | 6 → 6 | 0.011 | -0.472 |
| Jogador 5 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 28 → 35 | 0 | 6 → 6 | 0.087 | 0.000 |
| Jogador 5 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 35 → 35 | 8 | 6 → 6 | -0.066 | -0.621 |
| Jogador 5 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 35 → 35 | 8 | 6 → 6 | -0.045 | -0.621 |
| Jogador 5 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 35 → 44 | 0 | 6 → 6 | 0.032 | -0.863 |
| Jogador 5 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 44 → 54 | 0 | 6 → 7 | -0.045 | 0.000 |
| Jogador 5 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 54 → 65 | 0 | 7 → 7 | 0.157 | 0.664 |
| Jogador 5 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 65 → 75 | 0 | 7 → 7 | -0.102 | -0.621 |
| Jogador 5 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 85 | 0 | 7 → 7 | 0.087 | 0.000 |
| Jogador 5 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 85 → 96 | 0 | 7 → 7 | -0.148 | -0.846 |
| Jogador 5 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 96 → 107 | 0 | 7 → 7 | 0.111 | 0.679 |
| Jogador 5 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 107 → 109 | 8 | 7 → 7 | 0.000 | -0.879 |
| Jogador 5 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 109 → 115 | 4 | 7 → 7 | -0.102 | 0.000 |
| Jogador 5 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 115 → 126 | 0 | 7 → 7 | -0.060 | -0.879 |
| Jogador 5 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 126 → 137 | 0 | 7 → 7 | 0.032 | -0.879 |
| Jogador 5 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 137 → 148 | 0 | 7 → 7 | -0.060 | 0.000 |
| Jogador 5 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 148 → 159 | 0 | 7 → 7 | 0.060 | 0.950 |
| Jogador 5 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 159 → 169 | 0 | 7 → 7 | 0.163 | -0.921 |
| Jogador 5 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 169 → 180 | 0 | 7 → 7 | -0.177 | -0.892 |
| Jogador 5 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 180 → 191 | 0 | 7 → 7 | 0.266 | 0.000 |
| Jogador 5 | 5-5 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 191 → 191 | 0 | 7 → 7 | -0.147 | -0.892 |
- Jogador 5 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 25 ações e piorou em 28.
- Jogador 5 — estado final: ouro 191, nível 7, vida 9.0, colocação 6.
| Jogador 6 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.157 | 0.000 |
| Jogador 6 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.158 | 0.000 |
| Jogador 6 | 1-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | 0.018 | 0.000 |
| Jogador 6 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | -0.221 | 0.000 |
| Jogador 6 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 12 | 0 | 4 → 4 | 0.152 | -0.562 |
| Jogador 6 | 2-2 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 6 | 12 | 4 → 5 | -0.095 | -0.375 |
| Jogador 6 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 6 → 12 | 0 | 5 → 5 | 0.137 | -0.562 |
| Jogador 6 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 19 | 0 | 5 → 5 | 0.090 | 0.000 |
| Jogador 6 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 19 → 26 | 0 | 5 → 5 | -0.207 | -0.590 |
| Jogador 6 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 26 → 35 | 0 | 5 → 5 | 0.137 | -0.562 |
| Jogador 6 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 35 → 45 | 0 | 5 → 6 | -0.089 | 0.000 |
| Jogador 6 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 45 → 55 | 0 | 6 → 6 | 0.097 | 0.664 |
| Jogador 6 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 55 → 65 | 0 | 6 → 6 | -0.062 | -0.647 |
| Jogador 6 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 65 → 76 | 0 | 6 → 6 | 0.018 | -0.863 |
| Jogador 6 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 76 → 87 | 0 | 6 → 6 | 0.063 | 0.000 |
| Jogador 6 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 87 → 98 | 0 | 6 → 6 | -0.186 | -0.621 |
| Jogador 6 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 98 → 97 | 12 | 6 → 6 | 0.000 | -0.647 |
| Jogador 6 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 97 → 108 | 0 | 6 → 6 | 0.227 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 108 → 120 | 0 | 6 → 6 | -0.276 | -0.879 |
| Jogador 6 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 120 → 133 | 0 | 6 → 6 | 0.137 | -0.659 |
| Jogador 6 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 133 → 144 | 0 | 6 → 6 | -0.112 | 0.905 |
| Jogador 6 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 144 → 154 | 0 | 6 → 6 | 0.130 | 0.000 |
| Jogador 6 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 154 → 164 | 0 | 6 → 7 | -0.089 | -0.846 |
| Jogador 6 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 164 → 167 | 8 | 7 → 7 | 0.000 | -0.879 |
| Jogador 6 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 167 → 178 | 0 | 7 → 7 | 0.102 | 0.000 |
| Jogador 6 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 178 → 189 | 0 | 7 → 7 | -0.037 | -0.892 |
| Jogador 6 | 5-2 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 189 → 189 | 0 | 7 → 7 | 0.053 | -0.921 |
- Jogador 6 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 26 ações e piorou em 29.
- Jogador 6 — estado final: ouro 189, nível 7, vida 7.0, colocação 7.
| Jogador 7 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.111 | 0.000 |
| Jogador 7 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.102 | 0.000 |
| Jogador 7 | 1-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | 0.065 | 0.000 |
| Jogador 7 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | -0.102 | 0.000 |
| Jogador 7 | 2-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 9 | 4 | 4 → 5 | 0.000 | 0.458 |
| Jogador 7 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 9 → 17 | 0 | 5 → 5 | 0.112 | 0.585 |
| Jogador 7 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 17 | 8 | 5 → 5 | 0.010 | 0.585 |
| Jogador 7 | 2-4 | 5 | 8.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 17 → 20 | 4 | 5 → 5 | 0.032 | 0.000 |
| Jogador 7 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 20 → 11 | 16 | 5 → 6 | 0.000 | 0.486 |
| Jogador 7 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 11 → 20 | 0 | 6 → 6 | -0.018 | 0.620 |
| Jogador 7 | 2-7 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 20 → 15 | 12 | 6 → 6 | -0.004 | 0.000 |
| Jogador 7 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 15 → 25 | 0 | 6 → 6 | -0.035 | 0.691 |
| Jogador 7 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 25 → 27 | 8 | 6 → 7 | 0.013 | 0.691 |
| Jogador 7 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 27 → 30 | 8 | 7 → 7 | 0.000 | 0.868 |
| Jogador 7 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 30 → 32 | 8 | 7 → 7 | 0.010 | 0.000 |
| Jogador 7 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 32 → 35 | 8 | 7 → 7 | -0.009 | 0.651 |
| Jogador 7 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 35 → 47 | 0 | 7 → 7 | -0.003 | 0.691 |
| Jogador 7 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 47 → 59 | 0 | 7 → 7 | -0.102 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 59 → 73 | 0 | 7 → 7 | 0.025 | 0.888 |
| Jogador 7 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 73 → 87 | 0 | 7 → 7 | -0.021 | 0.704 |
| Jogador 7 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 87 → 101 | 0 | 7 → 7 | 0.128 | 0.905 |
| Jogador 7 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 101 → 114 | 0 | 7 → 7 | 0.082 | 0.000 |
| Jogador 7 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 114 → 124 | 4 | 7 → 7 | -0.014 | 0.939 |
| Jogador 7 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 124 → 138 | 0 | 7 → 7 | -0.027 | 0.939 |
| Jogador 7 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 138 → 151 | 0 | 7 → 8 | -0.046 | 0.000 |
| Jogador 7 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 151 → 165 | 0 | 8 → 8 | 0.038 | 0.961 |
| Jogador 7 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 165 → 175 | 4 | 8 → 8 | 0.005 | 0.961 |
| Jogador 7 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 175 → 181 | 8 | 8 → 8 | 0.000 | 0.950 |
| Jogador 7 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 181 → 190 | 4 | 8 → 8 | 0.000 | 0.000 |
| Jogador 7 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 190 → 200 | 4 | 8 → 8 | -0.056 | 0.978 |
| Jogador 7 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 200 → 214 | 0 | 8 → 8 | 0.032 | 0.945 |
| Jogador 7 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 214 → 227 | 0 | 8 → 8 | -0.115 | 0.000 |
| Jogador 7 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 227 → 237 | 0 | 8 → 8 | 0.169 | -0.900 |
| Jogador 7 | 6-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 237 → 248 | 0 | 8 → 8 | 0.014 | 0.995 |
| Jogador 7 | 6-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 248 → 250 | 8 | 8 → 8 | 0.000 | -0.927 |
| Jogador 7 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 250 → 256 | 4 | 8 → 8 | 0.000 | 0.000 |
| Jogador 7 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 256 → 267 | 0 | 8 → 8 | -0.111 | 0.971 |
| Jogador 7 | 6-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 267 → 277 | 0 | 8 → 8 | 0.070 | 0.000 |
| Jogador 7 | 6-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 277 → 287 | 0 | 8 → 8 | -0.001 | 0.000 |
| Jogador 7 | 7-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 287 → 299 | 0 | 8 → 8 | -0.025 | 1.002 |
| Jogador 7 | 7-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 299 → 309 | 0 | 8 → 8 | -0.016 | -0.950 |
| Jogador 7 | 7-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 309 → 320 | 0 | 8 → 8 | 0.030 | -0.917 |
| Jogador 7 | 7-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 320 → 331 | 0 | 8 → 9 | 0.059 | 0.000 |
| Jogador 7 | 7-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 331 → 342 | 0 | 9 → 9 | -0.073 | -0.917 |
| Jogador 7 | 7-6 | 3 | -10.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 0% | 342 → 342 | 0 | 9 → 9 | -0.125 | -0.950 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 1; mudanças de composição: 0; posicionamento melhorou em 35 ações e piorou em 33.
- Jogador 7 — estado final: ouro 342, nível 9, vida 18.0, colocação 2.
| Jogador 8 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.115 | 0.000 |
| Jogador 8 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.076 | 0.000 |
| Jogador 8 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.066 | 0.000 |
| Jogador 8 | 1-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 7 | 4 | 3 → 4 | -0.106 | 0.000 |
| Jogador 8 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 12 | 0 | 4 → 4 | 0.035 | -0.549 |
| Jogador 8 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 19 | 0 | 4 → 4 | -0.024 | -0.549 |
| Jogador 8 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 19 → 22 | 4 | 4 → 5 | 0.003 | 0.585 |
| Jogador 8 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 22 → 11 | 16 | 5 → 6 | 0.000 | 0.000 |
| Jogador 8 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 6 → 6 | 0.174 | -0.590 |
| Jogador 8 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 6 → 6 | -0.104 | 0.585 |
| Jogador 8 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 31 | 0 | 6 → 6 | 0.104 | 0.000 |
| Jogador 8 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 31 → 36 | 4 | 6 → 6 | -0.090 | 0.664 |
| Jogador 8 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 36 → 46 | 0 | 6 → 6 | -0.069 | 0.664 |
| Jogador 8 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 46 → 55 | 0 | 6 → 6 | -0.037 | -0.812 |
| Jogador 8 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 55 → 52 | 12 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 52 → 63 | 0 | 6 → 6 | 0.201 | 0.664 |
| Jogador 8 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 73 | 0 | 6 → 7 | -0.132 | -0.609 |
| Jogador 8 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 73 → 75 | 8 | 7 → 7 | -0.056 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 78 | 8 | 7 → 7 | 0.000 | 0.905 |
| Jogador 8 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 78 → 76 | 12 | 7 → 7 | 0.000 | -0.622 |
| Jogador 8 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 76 → 87 | 0 | 7 → 7 | 0.231 | -0.846 |
| Jogador 8 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 87 → 98 | 0 | 7 → 7 | -0.120 | 0.000 |
| Jogador 8 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 98 → 109 | 0 | 7 → 7 | -0.093 | 0.905 |
| Jogador 8 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 109 → 121 | 0 | 7 → 7 | 0.213 | 0.905 |
| Jogador 8 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 121 → 132 | 0 | 7 → 7 | -0.250 | 0.000 |
| Jogador 8 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 132 → 142 | 0 | 7 → 7 | 0.074 | -0.905 |
| Jogador 8 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 142 → 153 | 0 | 7 → 7 | 0.037 | -0.905 |
| Jogador 8 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 153 → 164 | 0 | 7 → 7 | 0.191 | -0.892 |
| Jogador 8 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 164 → 175 | 0 | 7 → 7 | -0.028 | 0.000 |
| Jogador 8 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 175 → 186 | 0 | 7 → 7 | -0.266 | -0.921 |
| Jogador 8 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 186 → 197 | 0 | 7 → 8 | 0.231 | 0.000 |
| Jogador 8 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 197 → 208 | 0 | 8 → 8 | 0.016 | 0.000 |
| Jogador 8 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 208 → 219 | 0 | 8 → 8 | -0.191 | 0.000 |
| Jogador 8 | 6-2 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 219 → 219 | 0 | 8 → 8 | 0.001 | -0.900 |
- Jogador 8 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 30 ações e piorou em 25.
- Jogador 8 — estado final: ouro 219, nível 8, vida 13.0, colocação 5.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **0**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 1 | 0 | 0 | 0 | 95 | 0 |
- Jogador 1 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (2, step 12): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (2, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (2, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (3, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (4, step 30): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (4, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (5, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (5, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (5, step 39): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (6, step 42): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (6, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (6, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (6, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (8, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (8, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (8, step 54): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (8, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (9, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (9, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (10, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (10, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (11, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (12, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (13, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (13, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (15, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (19, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (25, step 119): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (28, step 127): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (28, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (29, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (30, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (30, step 133): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (31, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (31, step 136): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (32, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (32, step 139): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (33, step 142): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (34, step 144): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (34, step 145): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (35, step 147): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (35, step 148): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (36, step 150): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (37, step 152): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (37, step 153): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 0 | 0 | 0 | 0 | 51 | 0 |
- Jogador 2 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (3, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (8, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (10, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (10, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (11, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (12, step 73): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (12, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (13, step 76): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (13, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (13, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (17, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (17, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (19, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (20, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (20, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (22, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 1 | 0 | 0 | 0 | 92 | 0 |
- Jogador 3 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (2, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (3, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (3, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (4, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (5, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (5, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (5, step 39): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (6, step 42): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (6, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (6, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (6, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (7, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (7, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (8, step 52): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (8, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (8, step 54): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (8, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (9, step 57): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (9, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (10, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (10, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (10, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (10, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (11, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (12, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (13, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (13, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (17, step 91): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (17, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (17, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (19, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (20, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (20, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (22, step 109): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (22, step 110): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (23, step 113): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (27, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (28, step 127): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (28, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (29, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (30, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (30, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (31, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (31, step 136): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (32, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (32, step 139): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (33, step 142): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (34, step 144): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (34, step 145): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (35, step 147): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (35, step 148): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (36, step 150): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (37, step 152): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (37, step 153): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (38, step 155): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (38, step 156): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (39, step 158): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (39, step 159): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (40, step 161): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (40, step 162): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (41, step 165): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (42, step 167): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (42, step 168): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (43, step 170): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (44, step 172): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (44, step 173): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (45, step 175): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (45, step 176): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 0 | 0 | 0 | 0 | 60 | 0 |
- Jogador 4 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (3, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (4, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (5, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (5, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (6, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (6, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (7, step 48): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (7, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (7, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (8, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (8, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 57): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 60): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (10, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (10, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (11, step 67): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (11, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (12, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (13, step 76): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (13, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (13, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (15, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (17, step 91): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (17, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (17, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (19, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (20, step 102): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (20, step 103): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (20, step 104): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (22, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (27, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (28, step 127): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (28, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (29, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (30, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (30, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (31, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (31, step 136): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (32, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (32, step 139): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (33, step 142): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (34, step 144): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (34, step 145): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (35, step 147): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (35, step 148): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (36, step 150): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (37, step 152): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (37, step 153): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (38, step 155): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (38, step 156): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 0 | 0 | 0 | 0 | 52 | 0 |
- Jogador 5 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (3, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (3, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (5, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 39): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (8, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (8, step 54): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (8, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (10, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (10, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (11, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (12, step 73): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (12, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (13, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (13, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (20, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (20, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (21, step 106): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (21, step 107): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (22, step 109): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (27, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (28, step 127): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (28, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (29, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (30, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (30, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 0 | 0 | 0 | 0 | 50 | 0 |
- Jogador 6 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (3, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (5, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (5, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (6, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (6, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (6, step 45): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (8, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (8, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (10, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (10, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (11, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (12, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (17, step 91): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (17, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (17, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (19, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (20, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (20, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (22, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (24, step 115): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (24, step 116): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (27, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 1 | 0 | 0 | 0 | 89 | 0 |
- Jogador 7 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (1, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (3, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (5, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (5, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (5, step 39): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (5, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (6, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (6, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (7, step 48): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (7, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (7, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (8, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (8, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 57): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 60): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (10, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (10, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 67): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 68): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (11, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 70): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (12, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (12, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (13, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (14, step 80): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (14, step 81): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (15, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (15, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (15, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (16, step 87): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (16, step 88): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (16, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (17, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (17, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (18, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (19, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (19, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (20, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (20, step 103): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (22, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (23, step 112): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (27, step 125): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (28, step 127): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (28, step 128): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (29, step 130): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (30, step 132): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (30, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (31, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (31, step 136): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (32, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (32, step 139): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (33, step 141): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (33, step 142): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (34, step 144): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (35, step 147): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (35, step 148): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (36, step 150): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (37, step 152): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (37, step 153): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (38, step 155): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (38, step 156): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (39, step 158): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (39, step 159): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (40, step 161): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (40, step 162): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (41, step 164): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (41, step 165): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (42, step 167): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (42, step 168): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (43, step 170): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (44, step 173): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (45, step 175): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (45, step 176): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 0 | 0 | 0 | 0 | 54 | 0 |
- Jogador 8 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (4, step 30): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (6, step 42): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (6, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (7, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 54): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (9, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (9, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (10, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (10, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (11, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (11, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (12, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (12, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (13, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (13, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (14, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (14, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 83): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (18, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (18, step 97): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (19, step 99): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (19, step 100): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 102): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 103): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 104): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (21, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (21, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (22, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (22, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (23, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (23, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (24, step 115): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (24, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 118): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (27, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (27, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 127): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (30, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (30, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 136): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (32, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (32, step 139): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (33, step 141): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (33, step 142): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 144): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 145): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 95 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 1 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 10** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 11** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 12** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 13** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 14** — ações: MOVE=2.
- **Jogador 1 · round 15** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 17** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 19** — ações: MOVE=2.
- **Jogador 1 · round 2** — ações: BUY=1, HOLD=1, MOVE=2.
- **Jogador 1 · round 20** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 21** — ações: MOVE=2.
- **Jogador 1 · round 22** — ações: MOVE=2.
- **Jogador 1 · round 23** — ações: MOVE=2.
- **Jogador 1 · round 24** — ações: MOVE=2.
- **Jogador 1 · round 25** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 26** — ações: MOVE=2.
- **Jogador 1 · round 27** — ações: MOVE=2.
- **Jogador 1 · round 28** — ações: MOVE=2.
- **Jogador 1 · round 29** — ações: MOVE=1.
- **Jogador 1 · round 3** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 30** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 31** — ações: MOVE=2.
- **Jogador 1 · round 32** — ações: MOVE=2.
- **Jogador 1 · round 33** — ações: MOVE=1.
- **Jogador 1 · round 34** — ações: MOVE=2.
- **Jogador 1 · round 35** — ações: MOVE=2.
- **Jogador 1 · round 36** — ações: MOVE=1.
- **Jogador 1 · round 37** — ações: MOVE=2.
- **Jogador 1 · round 4** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 1 · round 5** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 1 · round 6** — ações: BUY_XP=2, HOLD=1, MOVE=2.
- **Jogador 1 · round 7** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 8** — ações: BUY_XP=3, MOVE=1.
- **Jogador 1 · round 9** — ações: HOLD=1, MOVE=2.
| Jogador 2 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 2 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 10** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 11** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 12** — ações: BUY_XP=2, MOVE=1.
- **Jogador 2 · round 13** — ações: BUY_XP=2, MOVE=1.
- **Jogador 2 · round 14** — ações: MOVE=2.
- **Jogador 2 · round 15** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 17** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 19** — ações: MOVE=2.
- **Jogador 2 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 20** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 21** — ações: MOVE=2.
- **Jogador 2 · round 22** — ações: MOVE=2.
- **Jogador 2 · round 23** — ações: MOVE=2.
- **Jogador 2 · round 24** — ações: MOVE=2.
- **Jogador 2 · round 25** — ações: MOVE=2.
- **Jogador 2 · round 26** — ações: MOVE=2.
- **Jogador 2 · round 3** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 2 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 5** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 6** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 7** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 8** — ações: BUY_XP=1, MOVE=3.
- **Jogador 2 · round 9** — ações: HOLD=1, MOVE=2.
| Jogador 3 | 107 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 3 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 10** — ações: BUY_XP=2, MOVE=2.
- **Jogador 3 · round 11** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 12** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 13** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 14** — ações: MOVE=2.
- **Jogador 3 · round 15** — ações: BUY_XP=2, MOVE=1.
- **Jogador 3 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 17** — ações: BUY_XP=3.
- **Jogador 3 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 19** — ações: MOVE=2.
- **Jogador 3 · round 2** — ações: HOLD=1, MOVE=1.
- **Jogador 3 · round 20** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 21** — ações: MOVE=2.
- **Jogador 3 · round 22** — ações: BUY_XP=2.
- **Jogador 3 · round 23** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 24** — ações: MOVE=2.
- **Jogador 3 · round 25** — ações: MOVE=2.
- **Jogador 3 · round 26** — ações: MOVE=2.
- **Jogador 3 · round 27** — ações: MOVE=2.
- **Jogador 3 · round 28** — ações: MOVE=2.
- **Jogador 3 · round 29** — ações: MOVE=1.
- **Jogador 3 · round 3** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 3 · round 30** — ações: MOVE=2.
- **Jogador 3 · round 31** — ações: MOVE=2.
- **Jogador 3 · round 32** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 33** — ações: BUY_XP=1.
- **Jogador 3 · round 34** — ações: MOVE=2.
- **Jogador 3 · round 35** — ações: MOVE=2.
- **Jogador 3 · round 36** — ações: MOVE=1.
- **Jogador 3 · round 37** — ações: BUY_XP=2.
- **Jogador 3 · round 38** — ações: MOVE=2.
- **Jogador 3 · round 39** — ações: MOVE=2.
- **Jogador 3 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 40** — ações: MOVE=2.
- **Jogador 3 · round 41** — ações: MOVE=1.
- **Jogador 3 · round 42** — ações: MOVE=2.
- **Jogador 3 · round 43** — ações: MOVE=1.
- **Jogador 3 · round 44** — ações: MOVE=2.
- **Jogador 3 · round 45** — ações: MOVE=2.
- **Jogador 3 · round 5** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 3 · round 6** — ações: BUY_XP=2, HOLD=1, MOVE=2.
- **Jogador 3 · round 7** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 8** — ações: BUY=1, BUY_XP=2, MOVE=1.
- **Jogador 3 · round 9** — ações: BUY_XP=1, MOVE=1.
| Jogador 4 | 91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 4 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 10** — ações: BUY_XP=1, MOVE=1.
- **Jogador 4 · round 11** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 4 · round 12** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 13** — ações: BUY_XP=3.
- **Jogador 4 · round 14** — ações: MOVE=2.
- **Jogador 4 · round 15** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 17** — ações: BUY_XP=2, MOVE=1.
- **Jogador 4 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 19** — ações: MOVE=2.
- **Jogador 4 · round 2** — ações: HOLD=1.
- **Jogador 4 · round 20** — ações: BUY_XP=3.
- **Jogador 4 · round 21** — ações: MOVE=2.
- **Jogador 4 · round 22** — ações: MOVE=2.
- **Jogador 4 · round 23** — ações: MOVE=2.
- **Jogador 4 · round 24** — ações: MOVE=2.
- **Jogador 4 · round 25** — ações: MOVE=2.
- **Jogador 4 · round 26** — ações: MOVE=2.
- **Jogador 4 · round 27** — ações: MOVE=2.
- **Jogador 4 · round 28** — ações: MOVE=2.
- **Jogador 4 · round 29** — ações: MOVE=1.
- **Jogador 4 · round 3** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 4 · round 30** — ações: MOVE=2.
- **Jogador 4 · round 31** — ações: MOVE=2.
- **Jogador 4 · round 32** — ações: MOVE=2.
- **Jogador 4 · round 33** — ações: BUY_XP=1.
- **Jogador 4 · round 34** — ações: MOVE=2.
- **Jogador 4 · round 35** — ações: MOVE=2.
- **Jogador 4 · round 36** — ações: MOVE=1.
- **Jogador 4 · round 37** — ações: MOVE=2.
- **Jogador 4 · round 38** — ações: MOVE=2.
- **Jogador 4 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 5** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 6** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 7** — ações: BUY_XP=3.
- **Jogador 4 · round 8** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 9** — ações: BUY_XP=4.
| Jogador 5 | 78 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 5 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 10** — ações: BUY_XP=2, MOVE=2.
- **Jogador 5 · round 11** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 12** — ações: BUY_XP=2, MOVE=1.
- **Jogador 5 · round 13** — ações: BUY_XP=2, MOVE=1.
- **Jogador 5 · round 14** — ações: MOVE=2.
- **Jogador 5 · round 15** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 17** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 19** — ações: MOVE=1.
- **Jogador 5 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 20** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 21** — ações: BUY_XP=2.
- **Jogador 5 · round 22** — ações: BUY_XP=1, MOVE=1.
- **Jogador 5 · round 23** — ações: MOVE=2.
- **Jogador 5 · round 24** — ações: MOVE=2.
- **Jogador 5 · round 25** — ações: MOVE=2.
- **Jogador 5 · round 26** — ações: MOVE=2.
- **Jogador 5 · round 27** — ações: MOVE=2.
- **Jogador 5 · round 28** — ações: MOVE=2.
- **Jogador 5 · round 29** — ações: MOVE=1.
- **Jogador 5 · round 3** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 5 · round 30** — ações: MOVE=2.
- **Jogador 5 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 5** — ações: BUY_XP=1, MOVE=3.
- **Jogador 5 · round 6** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 7** — ações: MOVE=1.
- **Jogador 5 · round 8** — ações: BUY_XP=3, MOVE=1.
- **Jogador 5 · round 9** — ações: HOLD=1, MOVE=2.
| Jogador 6 | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 6 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 10** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 11** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 12** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 13** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 14** — ações: MOVE=2.
- **Jogador 6 · round 15** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 17** — ações: BUY_XP=3.
- **Jogador 6 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 19** — ações: MOVE=2.
- **Jogador 6 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 20** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 21** — ações: MOVE=2.
- **Jogador 6 · round 22** — ações: MOVE=2.
- **Jogador 6 · round 23** — ações: MOVE=2.
- **Jogador 6 · round 24** — ações: BUY_XP=2.
- **Jogador 6 · round 25** — ações: MOVE=2.
- **Jogador 6 · round 26** — ações: MOVE=2.
- **Jogador 6 · round 27** — ações: MOVE=2.
- **Jogador 6 · round 3** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 6 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 5** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 6** — ações: BUY_XP=3, MOVE=2.
- **Jogador 6 · round 7** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 8** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 9** — ações: HOLD=1, MOVE=2.
| Jogador 7 | 106 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 7 · round 1** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 10** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 11** — ações: BUY_XP=3, MOVE=1.
- **Jogador 7 · round 12** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 13** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 14** — ações: BUY_XP=2.
- **Jogador 7 · round 15** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 16** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 17** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 18** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 19** — ações: MOVE=2.
- **Jogador 7 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 20** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 21** — ações: MOVE=2.
- **Jogador 7 · round 22** — ações: MOVE=2.
- **Jogador 7 · round 23** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 24** — ações: MOVE=2.
- **Jogador 7 · round 25** — ações: MOVE=2.
- **Jogador 7 · round 26** — ações: MOVE=2.
- **Jogador 7 · round 27** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 28** — ações: BUY_XP=2.
- **Jogador 7 · round 29** — ações: BUY_XP=1.
- **Jogador 7 · round 3** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 7 · round 30** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 31** — ações: MOVE=2.
- **Jogador 7 · round 32** — ações: MOVE=2.
- **Jogador 7 · round 33** — ações: MOVE=2.
- **Jogador 7 · round 34** — ações: MOVE=1.
- **Jogador 7 · round 35** — ações: BUY_XP=2.
- **Jogador 7 · round 36** — ações: BUY_XP=1.
- **Jogador 7 · round 37** — ações: MOVE=2.
- **Jogador 7 · round 38** — ações: MOVE=2.
- **Jogador 7 · round 39** — ações: MOVE=2.
- **Jogador 7 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 40** — ações: MOVE=2.
- **Jogador 7 · round 41** — ações: MOVE=2.
- **Jogador 7 · round 42** — ações: MOVE=2.
- **Jogador 7 · round 43** — ações: MOVE=1.
- **Jogador 7 · round 44** — ações: MOVE=1.
- **Jogador 7 · round 45** — ações: MOVE=2.
- **Jogador 7 · round 5** — ações: BUY_XP=1, MOVE=3.
- **Jogador 7 · round 6** — ações: HOLD=1, MOVE=2.
- **Jogador 7 · round 7** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 9** — ações: BUY_XP=4.
| Jogador 8 | 83 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 8 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 8 · round 10** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 11** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 12** — ações: BUY_XP=1, MOVE=1.
- **Jogador 8 · round 13** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 14** — ações: MOVE=2.
- **Jogador 8 · round 15** — ações: BUY_XP=3.
- **Jogador 8 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 17** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 18** — ações: BUY_XP=2, MOVE=1.
- **Jogador 8 · round 19** — ações: BUY_XP=2.
- **Jogador 8 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 20** — ações: BUY_XP=3.
- **Jogador 8 · round 21** — ações: MOVE=2.
- **Jogador 8 · round 22** — ações: MOVE=2.
- **Jogador 8 · round 23** — ações: MOVE=2.
- **Jogador 8 · round 24** — ações: MOVE=2.
- **Jogador 8 · round 25** — ações: MOVE=2.
- **Jogador 8 · round 26** — ações: MOVE=2.
- **Jogador 8 · round 27** — ações: MOVE=2.
- **Jogador 8 · round 28** — ações: MOVE=2.
- **Jogador 8 · round 29** — ações: MOVE=1.
- **Jogador 8 · round 3** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 30** — ações: MOVE=2.
- **Jogador 8 · round 31** — ações: MOVE=2.
- **Jogador 8 · round 32** — ações: MOVE=2.
- **Jogador 8 · round 33** — ações: MOVE=2.
- **Jogador 8 · round 34** — ações: MOVE=2.
- **Jogador 8 · round 4** — ações: BUY_XP=1, HOLD=1, MOVE=2.
- **Jogador 8 · round 5** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 6** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 7** — ações: BUY_XP=1.
- **Jogador 8 · round 8** — ações: BUY_XP=4.
- **Jogador 8 · round 9** — ações: HOLD=1, MOVE=2.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| LOW | Jogador 1 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-2 | 127 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 1-3 | 186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 1-3 | 187 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-4 | 257 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-2 | 408 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-2 | 409 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-4 | 537 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-4 | 538 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-5 | 597 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-5 | 598 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-7 | 716 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-2 | 834 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-2 | 835 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-4 | 942 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-5 | 1001 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-5 | 1002 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-6 | 1061 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 1120 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 1121 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-1 | 1169 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-1 | 1170 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-3 | 1277 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-4 | 1325 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-5 | 1373 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-6 | 1421 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-7 | 1468 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-1 | 1516 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-3 | 1612 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-4 | 1648 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-4 | 1649 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-5 | 1696 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-5 | 1697 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-6 | 1745 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 6-1 | 1844 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 6-1 | 1845 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 6-2 | 1895 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 6-2 | 1896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 6-3 | 1946 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 6-3 | 1947 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 6-4 | 1983 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 6-5 | 2032 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 6-5 | 2033 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-1 | 57 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-2 | 116 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-3 | 186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-3 | 187 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 246 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-4 | 247 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-1 | 306 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-2 | 365 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-3 | 424 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-3 | 425 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-4 | 496 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-5 | 555 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-5 | 556 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-6 | 615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-7 | 674 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-1 | 733 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-2 | 791 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-3 | 839 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-3 | 840 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-4 | 899 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-4 | 900 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-5 | 959 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-6 | 1018 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-7 | 1077 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-7 | 1078 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-1 | 1126 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-1 | 1127 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-2 | 1186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-3 | 1234 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-4 | 1282 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-5 | 1330 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-6 | 1378 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-7 | 1426 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-7 | 1427 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 5-1 | 1476 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 5-1 | 1477 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-2 | 103 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 1-3 | 173 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-4 | 232 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-1 | 302 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-2 | 383 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-3 | 442 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-4 | 512 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-5 | 585 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-6 | 659 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 718 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 897 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 3-4 | 955 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 1016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 1017 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 3-6 | 1074 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 1075 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 3-7 | 1138 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 1188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 4-2 | 1251 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1301 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 4-4 | 1347 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 4-5 | 1396 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1448 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1548 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 5-3 | 1652 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-4 | 1688 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1740 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1741 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-6 | 1791 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-6 | 1792 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-7 | 1839 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-1 | 1887 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-2 | 1940 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-2 | 1941 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 6-4 | 2033 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-5 | 2080 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-7 | 2186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-1 | 2239 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-3 | 2344 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-3 | 2345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 7-4 | 2384 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-4 | 2385 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 7-5 | 2438 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-5 | 2439 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| HIGH | Jogador 3 | 5-2 | 1626 | TEXT_MOVE_OSCILLATION | Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados. |
| LOW | Jogador 4 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-2 | 91 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-3 | 161 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 1-4 | 220 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-1 | 279 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-2 | 338 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-3 | 395 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-4 | 454 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-5 | 522 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-6 | 595 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-7 | 669 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-1 | 732 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-2 | 789 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-3 | 841 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-4 | 904 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-5 | 967 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 3-6 | 1027 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-7 | 1090 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-1 | 1142 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-2 | 1199 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-3 | 1251 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 4-4 | 1303 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-5 | 1355 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-6 | 1407 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 4-7 | 1459 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-1 | 1511 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-2 | 1563 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-3 | 1615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 5-4 | 1653 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-5 | 1705 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 5-6 | 1757 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-7 | 1809 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 6-1 | 1857 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 6-2 | 1909 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 6-3 | 1961 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 6-4 | 1999 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 6-5 | 2051 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 6-6 | 2104 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 6-6 | 2105 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-2 | 115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-3 | 185 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-4 | 244 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-1 | 315 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-2 | 374 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-3 | 436 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-4 | 507 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-5 | 570 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-6 | 644 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-7 | 707 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-1 | 767 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-2 | 827 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-3 | 879 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-4 | 942 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-5 | 1005 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-6 | 1068 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-7 | 1131 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-1 | 1182 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-2 | 1245 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-3 | 1291 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-4 | 1340 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-5 | 1392 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-6 | 1444 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-7 | 1496 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-1 | 1548 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-2 | 1600 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 5-3 | 1652 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-4 | 1690 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 5-5 | 1743 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-5 | 1744 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-1 | 57 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-2 | 116 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-3 | 186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-4 | 245 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-4 | 246 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-1 | 305 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-2 | 386 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-2 | 387 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-3 | 446 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-4 | 505 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-5 | 564 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-5 | 565 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-6 | 624 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-7 | 683 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 684 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-1 | 743 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-2 | 802 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 803 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-3 | 851 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-4 | 910 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-5 | 969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 970 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-6 | 1027 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 1028 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-7 | 1087 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-1 | 1135 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 1136 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-2 | 1195 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-3 | 1243 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-3 | 1244 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-4 | 1292 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-5 | 1340 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1341 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-6 | 1387 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1388 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-7 | 1436 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 5-1 | 1484 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 5-2 | 1533 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 5-2 | 1534 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-2 | 115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-3 | 185 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-4 | 244 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-1 | 315 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-2 | 374 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-3 | 432 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-4 | 506 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-5 | 574 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-6 | 635 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-7 | 704 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-1 | 767 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 991 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 1115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 1116 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-1 | 1166 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 1167 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-2 | 1230 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 1231 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-3 | 1281 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1331 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 4-5 | 1380 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 4-6 | 1432 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-1 | 1532 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-2 | 1581 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-3 | 1627 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-4 | 1662 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-6 | 1761 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-7 | 1811 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-7 | 1812 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 6-1 | 1862 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 6-2 | 1913 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 6-3 | 1960 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 6-4 | 1996 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 6-5 | 2049 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-6 | 2102 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 6-7 | 2155 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 7-2 | 2261 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-4 | 2353 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 7-5 | 2405 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-6 | 2459 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 7-6 | 2460 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| HIGH | Jogador 7 | 3-5 | 1003 | TEXT_MOVE_OSCILLATION | Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados. |
| LOW | Jogador 8 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-2 | 103 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-3 | 162 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-4 | 232 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-1 | 291 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-2 | 350 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-3 | 411 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-4 | 479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-5 | 542 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-6 | 605 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-7 | 668 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-1 | 730 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-2 | 793 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-3 | 845 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-4 | 902 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-5 | 965 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-6 | 1028 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-7 | 1088 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-1 | 1134 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-2 | 1191 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-3 | 1243 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 4-4 | 1295 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-5 | 1347 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-6 | 1399 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 4-7 | 1451 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-1 | 1503 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-2 | 1555 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-3 | 1607 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-4 | 1645 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-5 | 1697 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-6 | 1749 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-7 | 1801 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 6-1 | 1853 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-2 | 1906 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-2 | 1907 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
