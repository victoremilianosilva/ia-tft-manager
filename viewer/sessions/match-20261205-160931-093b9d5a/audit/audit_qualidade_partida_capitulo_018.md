<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v1
- Match: 093b9d5a-53fb-42fa-bbcc-d262c01aa908
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 45 / 7
- Último step concluído: 177
- Jogadores ainda vivos: 3

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 282

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1469 | sim |
| Economic Controller | 680 | sim |
| Economy evidence records | 1469 | sim |
| Economy evidence valid | 0 | unavailable |
| Board evidence records | 1469 | sim |
| Board evidence valid | 0 | unavailable |
| Item evidence records | 1469 | sim |
| Item evidence valid | 0 | unavailable |
| Unit Priority | 1469 | sim |
| Lineup Planner | 1469 | sim |
| Composition Intelligence | 1469 | sim |
| Action Evaluator baseline | 680 | sim |
| Contextual Action Evaluator | 680 | sim |
| Ações PPO observadas | 725 | sim |
| Outcomes | 282 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline/contextual disponíveis: 0
- Divergências baseline/contextual: 0
- Registros sem versão (legado): 0
- Schemas incompatíveis: 1469
- Erros de parsing: 0

## Comparação observacional com PPO

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 725 |
| Contextual | 0 | 0 | 0 | 725 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 725 |
| Contextual | 0 | 0 | 0 | 725 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Timeline correlacionada

### Jogador 1 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=73]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=81]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 4 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=97]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=161]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=16]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=17]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 3 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=27]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=185]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=249]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=27]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=28]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 4 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=257]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=297]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=39]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=40]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=41]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=42]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=52]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=321]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=353]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=361]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=52]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=53]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=55]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 5 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=369]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=417]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=65]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=66]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=67]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=68]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=69]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=425]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=441]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=449]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=79]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=80]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=81]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=465]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=91]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=92]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=93]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=94]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=104]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=545]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=104]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=105]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=106]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=116]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=561]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=116]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=117]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=118]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=128]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=609]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=128]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=130]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=657]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=673]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=142]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=697]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=729]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=154]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=737]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=761]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=165]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=175]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=769]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=801]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=175]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=177]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=187]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=809]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=825]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=187]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=189]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=849]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=865]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=200]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=201]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=211]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=889]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=905]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=913]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=921]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=213]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=929]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=953]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=223]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=224]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=234]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=961]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=977]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=985]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=993]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=234]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=235]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=236]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1001]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1009]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1017]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1025]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=246]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=247]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1033]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1041]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1049]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1057]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=257]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=258]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=268]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1065]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1073]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1081]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1089]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=268]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=269]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=279]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1097]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1105]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1113]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1121]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=279]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=280]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=290]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1129]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1137]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1145]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1153]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=291]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=301]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1161]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1169]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1177]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1185]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=301]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=302]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=312]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1192]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1199]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1206]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1213]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=312]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=313]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1219]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1225]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1231]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1237]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=323]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=324]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=334]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1243]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1243]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1249]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1255]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=334]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=344]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1261]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1267]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1273]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1279]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=344]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=345]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=355]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1284]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1289]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1294]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1299]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=355]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=356]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=366]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1304]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1309]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1314]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1319]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=366]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=367]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=377]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1324]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1329]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1334]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1339]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=377]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=378]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=388]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1344]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1349]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1354]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1359]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=388]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=389]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=399]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1363]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1367]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1371]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1375]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=399]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=400]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=410]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1379]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1379]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1383]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1387]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=410]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=420]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1391]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1391]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1395]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1399]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=420]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=421]: MOVE_BOARD → MOVE
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 2 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=74]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=82]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=14) · PPO actions: 3 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=98]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=162]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=15]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 4 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=26]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=186]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=250]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=26]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=27]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=28]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 3 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=258]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=298]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=40]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=41]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=322]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=354]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=362]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=51]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=52]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=53]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=63]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=370]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=418]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=63]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=64]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=65]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=75]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=426]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=450]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=75]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=77]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=466]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=87]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=88]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=89]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=90]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=546]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=100]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=101]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=102]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=562]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=112]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=113]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=114]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=610]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=124]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=125]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=126]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=658]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=674]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=136]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=137]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=138]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=698]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=730]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=148]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=149]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=150]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=160]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=738]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=762]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=160]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=161]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=770]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=802]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=171]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=172]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=810]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=183]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=184]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=195]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=850]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=866]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=195]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=196]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=197]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=207]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=890]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=906]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=922]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=207]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=208]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=209]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=930]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=954]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=219]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=220]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=230]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=962]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=978]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=994]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=230]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=231]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=232]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=242]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1002]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1010]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1018]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1026]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=242]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=243]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1034]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1042]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1050]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1058]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=253]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=254]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1066]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1074]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1082]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1090]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=264]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=265]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=275]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1098]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1106]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1114]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1122]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=275]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=276]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=286]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1130]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1138]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1146]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1154]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=286]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=287]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1162]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1162]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1170]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1178]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=297]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=298]: MOVE_BOARD → MOVE
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 3 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=75]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=83]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 2 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=99]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=163]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=15]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 4 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=187]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=251]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=25]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=26]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=27]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=28]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 3 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=259]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=299]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=38]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=40]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=50]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=323]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=355]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=363]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=50]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=51]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=52]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=53]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 5 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=63]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=371]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=419]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=63]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=64]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=66]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=67]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=427]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=443]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=451]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=77]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=78]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=79]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=467]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=89]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=91]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=92]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=547]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=102]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=103]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=104]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=105]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=115]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=563]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=115]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=116]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=117]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=118]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=128]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=611]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=643]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=128]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=130]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=659]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=675]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=142]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=699]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=731]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=154]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=739]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=763]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=165]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=175]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=771]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=175]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=176]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=177]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=187]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=811]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=835]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=187]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=189]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=851]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=867]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=883]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=199]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=200]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=201]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=211]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=891]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=907]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=923]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=213]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=931]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=955]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=223]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=224]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=234]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=963]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=979]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=995]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=234]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=235]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=236]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1003]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1011]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1019]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1027]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=246]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=247]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1035]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1043]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1051]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1059]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=257]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=258]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=268]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1067]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1075]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1083]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1091]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=268]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=269]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=279]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1099]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1107]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1115]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1123]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=279]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=280]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=290]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1131]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1139]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1147]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1155]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=291]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=301]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1163]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1171]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1179]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1186]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=301]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=302]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=312]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1193]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1200]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1207]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1214]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=312]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=313]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1220]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1226]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1232]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1238]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=323]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=324]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=334]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1244]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1244]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1250]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1256]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=334]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=344]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1262]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1268]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1274]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1280]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=344]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=345]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=355]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1285]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1290]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1295]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1300]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=355]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=356]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=366]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1305]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1310]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1315]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1320]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=366]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=367]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=377]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1325]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1330]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1335]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1340]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=377]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=378]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=388]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1345]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1350]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1355]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1360]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=388]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=389]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=399]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1364]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1368]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1372]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1376]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=399]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=400]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=410]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1380]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1380]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1384]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1388]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=410]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=420]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1392]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1396]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1400]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1403]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=420]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=421]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=431]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1406]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1409]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1412]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1415]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=431]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=432]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=442]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1417]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1419]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1421]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1423]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=442]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=443]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=453]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1425]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1427]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1429]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1431]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=453]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=454]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=464]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1433]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1435]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1437]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1439]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=464]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=465]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 42 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=475]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1441]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1443]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1445]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1447]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=475]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=476]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 43 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=486]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1449]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1449]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1451]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1453]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=486]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 44 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=496]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1455]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1459]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1461]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=496]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=497]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 45 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=507]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1463]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1465]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1467]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1469]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=507]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=508]: MOVE_BOARD → MOVE
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 4 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=76]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=84]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 1 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=100]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=164]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=14]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 4 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=188]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=252]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=24]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=26]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=27]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 3 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=37]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=260]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=300]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=38]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=39]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=49]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=324]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=356]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=49]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=50]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=51]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=61]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=372]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=420]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=62]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=63]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=73]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=428]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=452]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=73]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=74]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=75]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=85]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=468]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=85]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=86]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=87]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=548]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=97]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=98]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=99]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=100]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=110]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=564]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=110]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=111]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=112]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=113]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=612]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=644]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=123]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=124]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=125]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=126]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=660]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=676]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=136]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=137]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=138]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=700]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=732]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=148]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=149]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=150]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=160]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=740]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=764]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=160]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=161]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=772]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=171]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=172]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=812]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=183]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=184]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=195]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=852]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=868]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=884]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=195]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=196]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=197]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=207]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=892]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=908]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=924]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=207]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=208]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=209]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=932]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=948]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=219]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=220]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=230]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=964]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=980]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=988]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=996]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=230]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=231]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=232]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=242]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1004]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1012]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1020]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1028]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=242]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=243]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1036]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1044]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1052]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1060]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=253]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=254]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1068]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1076]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1084]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1092]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=264]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=265]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=275]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1100]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1108]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1116]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1124]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=275]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=276]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=286]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1132]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1140]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1148]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1156]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=286]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=287]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1164]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1172]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1180]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1187]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=297]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=298]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=308]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1194]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1201]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1208]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1215]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=308]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=309]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=319]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1221]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1227]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1239]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=319]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=320]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=330]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1245]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1245]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1251]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1257]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=330]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=340]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1263]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1269]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1275]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1281]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=340]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=341]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=351]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1286]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1291]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1296]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1301]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=351]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=352]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1306]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1311]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1316]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1321]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=362]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=363]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=373]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1326]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1331]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1336]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1341]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=373]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_4_log.json seq=374]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=384]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1346]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1351]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1356]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1361]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=384]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=385]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=395]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1365]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1369]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1373]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1377]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=395]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=396]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=406]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1381]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1381]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1385]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1389]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=406]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=416]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1393]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1397]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1401]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1404]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=416]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=417]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=427]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1407]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1407]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1410]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1413]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=427]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=428]: MOVE_BOARD → MOVE
- Outcome observado: placement=3 (correlação, não causalidade)

### Jogador 5 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=77]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=85]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=14) · PPO actions: 3 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=101]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=165]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=15]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 4 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=26]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=189]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=253]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=26]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=27]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=28]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 3 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=261]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=301]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=40]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=41]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=325]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=357]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=51]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=52]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=53]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=54]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=373]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=421]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=64]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=66]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=429]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=453]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=77]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=78]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=88]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=469]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=88]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=89]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=90]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=91]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=549]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=101]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=102]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=103]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=565]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=113]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=114]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=115]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=116]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=126]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=613]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=126]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=127]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=128]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=661]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=677]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=138]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=139]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=140]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=150]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=701]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=733]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=150]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=151]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=152]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=162]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=741]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=765]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=162]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=163]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=173]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=773]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=797]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=173]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=174]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=175]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=185]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=813]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=185]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=186]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=187]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=197]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=853]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=869]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=885]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=197]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=198]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=199]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=209]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=893]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=909]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=925]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=209]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=211]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=221]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=933]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=949]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=221]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=222]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=965]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=981]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=989]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=997]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=232]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=234]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1005]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1013]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1021]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1029]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=244]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=245]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1037]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1045]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1053]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1061]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=255]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1069]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1077]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1085]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1093]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=267]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1101]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1109]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1117]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1125]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=277]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=278]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1133]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1141]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1149]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1157]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=288]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=289]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1165]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1173]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1181]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1188]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=299]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=300]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1195]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1202]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1209]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1216]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=310]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=311]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=321]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1222]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1228]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1234]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1240]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=321]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=322]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=332]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1246]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1246]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1252]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1258]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=332]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=342]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1264]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1264]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1270]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1276]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=342]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=343]: MOVE_BOARD → MOVE
- Outcome observado: placement=6 (correlação, não causalidade)

### Jogador 6 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=78]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=86]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=14) · PPO actions: 3 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=102]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=166]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=15]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 4 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=26]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=190]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=254]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=26]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=27]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=28]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 3 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=262]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=302]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=40]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=41]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=326]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=358]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=366]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=51]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=52]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=53]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 5 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=63]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=374]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=422]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=63]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=64]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=65]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=66]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=67]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=430]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=446]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=454]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=77]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=78]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=79]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=470]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=89]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=90]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=91]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=550]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=101]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=102]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=103]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=566]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=113]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=114]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=115]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=614]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=646]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=125]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=126]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=127]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=137]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=662]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=137]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=138]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=139]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=149]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=702]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=726]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=734]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=149]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=150]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=151]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=161]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=742]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=766]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=161]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=162]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=172]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=774]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=172]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=173]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=174]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=184]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=814]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=830]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=184]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=185]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=186]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=196]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=854]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=870]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=886]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=196]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=197]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=198]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=208]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=894]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=910]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=926]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=208]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=209]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=210]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=220]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=934]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=950]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=958]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=220]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=221]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=231]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=966]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=982]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=990]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=998]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=231]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=232]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=233]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=243]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1006]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1014]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1022]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1030]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=243]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=244]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=254]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1038]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1046]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1054]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1062]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=254]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=255]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=265]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1070]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1078]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1086]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1094]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=265]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=266]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=276]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1102]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1110]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1118]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1126]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=276]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=277]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=287]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1134]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1142]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1150]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1158]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=287]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=288]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=298]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1166]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1174]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1182]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1189]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=298]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=299]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=309]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1196]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1196]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1203]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1210]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=309]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=310]: MOVE_BOARD → MOVE
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 7 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 3 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=79]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=87]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=14) · PPO actions: 3 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=103]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=167]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=15]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 4 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=26]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=191]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=255]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=26]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=27]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=28]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 3 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=263]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=303]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=40]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=41]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=327]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=359]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=367]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=51]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=52]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=53]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=54]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=375]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=423]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=64]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=66]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=431]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=447]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=455]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=76]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=77]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=78]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=88]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=471]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=88]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=89]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=90]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=91]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=551]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=101]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=102]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=103]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=104]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=567]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=114]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=115]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=116]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=126]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=615]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=639]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=126]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=127]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=128]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=129]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=139]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=663]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=139]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=141]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=151]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=703]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=727]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=735]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=151]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=152]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=153]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=163]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=743]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=767]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=163]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=164]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=174]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=775]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=799]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=174]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=175]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=176]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=186]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=815]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=186]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=187]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=188]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=198]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=855]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=871]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=887]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=198]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=200]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=895]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=927]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=212]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=935]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=951]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=959]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=967]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=983]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=991]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=999]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=234]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=235]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=245]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1007]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1015]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1023]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1031]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=245]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=246]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=256]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1039]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1047]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1055]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1063]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=256]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=257]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=267]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1071]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1079]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1087]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1095]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=267]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=268]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1103]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1111]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1119]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1127]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=278]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=279]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1135]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1143]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1151]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1159]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=289]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=290]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=300]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1167]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1175]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1183]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1190]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=300]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=301]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=311]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1197]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1204]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1211]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1217]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=311]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=312]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=322]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1223]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1229]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1235]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1241]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=322]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=323]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=333]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1247]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1247]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1253]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1259]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=333]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=343]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1265]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1271]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1277]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1282]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=343]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=344]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=354]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1287]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1292]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1297]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1302]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=354]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=355]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=365]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1307]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1312]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1317]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1322]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=365]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=366]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=376]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1327]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1332]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1337]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1342]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=376]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=377]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=387]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1347]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1352]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1357]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1362]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=387]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=388]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=398]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1366]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1370]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1374]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1378]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=398]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=399]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=409]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1382]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1382]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1386]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1390]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=409]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=419]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1394]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1398]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1402]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1405]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=419]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=420]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=430]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1408]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1411]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1414]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1416]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=430]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=431]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=441]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1418]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1420]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1422]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1424]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=441]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=442]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=452]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1426]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1428]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1430]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1432]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=452]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=453]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=463]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1434]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1436]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1438]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1440]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=463]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=464]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 42 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=474]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1442]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1444]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1446]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1448]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=474]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=475]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 43 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=485]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1450]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1450]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1452]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1454]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=485]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 44 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=495]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1456]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1458]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1460]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1462]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=495]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=496]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 45 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=506]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1464]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1464]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1466]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1468]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=506]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=507]: MOVE_BOARD → MOVE
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 8 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=14) · PPO actions: 2 · Composition snapshots: 12 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=80]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=88]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=14) · PPO actions: 3 · Composition snapshots: 11 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=104]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=168]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=15]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 3 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=192]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=256]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=26]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=27]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 4 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=37]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=264]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=37]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=38]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=40]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=50]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=328]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=360]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=368]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=50]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=51]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=52]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=62]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=376]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=424]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=62]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=63]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=64]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=74]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=432]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=456]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=74]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=75]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=76]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=86]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=472]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=86]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=87]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=88]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=89]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=99]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=552]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=99]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=100]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=101]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=111]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=568]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=111]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=112]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=113]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=616]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=640]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=648]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=123]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=124]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=125]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=664]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=135]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=136]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=137]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=704]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=736]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=147]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=148]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=149]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=744]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=768]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=159]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=160]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=776]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=800]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=170]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=171]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=172]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=816]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=832]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=182]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=183]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=184]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=856]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=888]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=194]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=195]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=196]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=896]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=920]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=928]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=206]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=207]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=208]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=936]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=952]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=960]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=218]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=219]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=968]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=984]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=992]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=229]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=230]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=231]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=241]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1008]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1016]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1024]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1032]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=241]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=242]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=252]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1040]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1048]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1056]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1064]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=252]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=253]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=263]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1072]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1080]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1088]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1096]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=263]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=264]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1104]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1112]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1120]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1128]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=274]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=275]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=285]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1136]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1144]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1152]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1160]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=285]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=286]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=296]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1168]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1176]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1184]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1191]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=296]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=297]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=307]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1198]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1205]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1212]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1218]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=307]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=308]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=318]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1224]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1230]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1236]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1242]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=318]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=319]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=329]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1248]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1248]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1254]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1260]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=329]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=339]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1266]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1272]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1278]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1283]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=339]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=340]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1288]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1293]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1298]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1303]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=350]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=351]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=361]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1308]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1313]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1318]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1323]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=361]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=362]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=372]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1328]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1333]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1338]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1343]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=372]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=373]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=383]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1348]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1348]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1353]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1358]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=383]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=384]: MOVE_BOARD → MOVE
- Outcome observado: placement=5 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação com PPO usa a ação observada no log e a recomendação temporalmente mais próxima no mesmo jogador/round.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
