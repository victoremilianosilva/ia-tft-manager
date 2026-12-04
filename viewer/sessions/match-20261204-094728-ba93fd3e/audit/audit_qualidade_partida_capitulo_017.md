<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v1
- Match: ba93fd3e-954d-4ba4-a26e-e451674f5bc3
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 35 / 6
- Último step concluído: 110
- Jogadores ainda vivos: 3

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 247

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1024 | sim |
| Economic Controller | 661 | sim |
| Economy evidence records | 1024 | sim |
| Economy evidence valid | 862 | sim |
| Board evidence records | 1024 | sim |
| Board evidence valid | 862 | sim |
| Item evidence records | 1024 | sim |
| Item evidence valid | 862 | sim |
| Unit Priority | 1024 | sim |
| Lineup Planner | 1024 | sim |
| Composition Intelligence | 1024 | sim |
| Action Evaluator baseline | 661 | sim |
| Contextual Action Evaluator | 661 | sim |
| Ações PPO observadas | 524 | sim |
| Outcomes | 247 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline/contextual disponíveis: 862
- Divergências baseline/contextual: 161
- Registros sem versão (legado): 0
- Schemas incompatíveis: 1024
- Erros de parsing: 0

## Comparação observacional com PPO

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 524 |
| Contextual | 0 | 0 | 0 | 524 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 524 |
| Contextual | 0 | 0 | 0 | 524 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Timeline correlacionada

### Jogador 1 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=33]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=49]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 3 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=57]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=81]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=97]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=14]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=15]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=26]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=105]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=121]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=129]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=26]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=27]: SELL → SELL
- PPO observado [player_1_log.json seq=28]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=145]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=161]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=40]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=50]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=185]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=193]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=201]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=50]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=51]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=61]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=217]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=225]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=61]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=62]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=249]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=265]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=72]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=73]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=74]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=289]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=289]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=297]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=84]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:0:9:41:native:Colosso:22,40,72,15,42,7,13@1
- Strategic Planner [shadow_planning seq=94]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=313]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=321]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=329]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=94]: SELL → SELL
- PPO observado [player_1_log.json seq=95]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=96]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:9:41:native:Colosso:22,40,72,15,42,7,13@1
- Strategic Planner [shadow_planning seq=106]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=353]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=385]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=106]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=108]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:9:41:native:Colosso:22,40,72,15,42,7,13@1
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=393]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=118]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:9:41:native:Colosso:22,40,72,15,42,7,13@1
- Strategic Planner [shadow_planning seq=128]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=417]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=441]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=128]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=129]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:9:41:native:Colosso:22,40,72,15,42,7,13@1
- Strategic Planner [shadow_planning seq=139]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=449]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=139]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=140]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:0:9:41:native:Colosso:22,40,72,15,42,7,13@1
- Strategic Planner [shadow_planning seq=150]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=481]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=489]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=505]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=150]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=151]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=161]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=161]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=162]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=172]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=545]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=561]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=172]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=173]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=577]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=601]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=183]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=184]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=609]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=609]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=194]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=633]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=204]: SELL → SELL
- PPO observado [player_1_log.json seq=205]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=665]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=673]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=215]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=216]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=697]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=226]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=228]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=729]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=238]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=239]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=761]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=777]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=249]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=250]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=793]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=801]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=817]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=261]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=825]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=825]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=271]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=849]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=865]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=281]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=282]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:14:62:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:0:27:112:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=292]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=880]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=887]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=901]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=887]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=894]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=292]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=293]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:27:112:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=906]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=921]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=303]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=304]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:27:112:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=926]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=931]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=314]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=315]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:27:112:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=326]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=946]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=951]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=961]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=326]: SELL → SELL
- PPO observado [player_1_log.json seq=328]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 31 (same_player_round)
- Strategic reviews únicos: 4 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:27:112:native:Enfeitiçador:41,20,28,3,11,55,30@3, native-candidate-set:v1:1:0:31:128:native:Primordial:40,52,69,49@4
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=966]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=971]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=976]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=966]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=971]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=976]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=338]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:31:128:native:Primordial:40,52,69,49@4
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=980]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=984]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=988]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=992]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=348]: SELL → SELL
- PPO observado [player_1_log.json seq=350]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:31:128:native:Primordial:40,52,69,49@4
- Strategic Planner [shadow_planning seq=360]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=996]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1004]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1008]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=360]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=361]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:31:128:native:Primordial:40,52,69,49@4
- Strategic Planner [shadow_planning seq=371]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1010]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1016]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1012]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1014]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1016]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=371]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=372]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 35 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:31:128:native:Primordial:40,52,69,49@4
- Strategic Planner [shadow_planning seq=382]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1018]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1020]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1018]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1020]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1022]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=382]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=383]: SELL → SELL
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 2 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 5 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=34]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=50]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=2]: SELL → SELL
- PPO observado [player_2_log.json seq=3]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=4]: SELL → SELL
- PPO observado [player_2_log.json seq=5]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=6]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=16]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=58]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=74]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=82]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=98]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=16]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=17]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=18]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=19]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=29]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=106]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=122]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=130]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=29]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=30]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=31]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=41]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=146]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=162]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=42]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=43]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=53]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=186]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=194]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=202]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=54]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=218]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=242]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=226]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=65]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=250]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=282]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=266]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=76]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=77]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=78]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=88]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=290]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=306]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=290]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=298]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=88]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=98]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=314]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=330]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=98]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=99]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=100]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=110]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=354]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=386]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=110]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=111]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=112]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=122]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=394]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=410]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=122]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=132]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=418]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=132]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=133]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=450]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=474]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=474]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=143]: SELL → SELL
- PPO observado [player_2_log.json seq=144]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=154]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=482]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=490]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=154]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=155]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=165]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=522]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=165]: SELL → SELL
- PPO observado [player_2_log.json seq=166]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=546]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=570]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=176]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=177]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=187]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=578]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=187]: SELL → SELL
- PPO observado [player_2_log.json seq=189]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=610]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=610]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=199]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=209]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=634]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=209]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=210]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=220]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=666]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=674]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=221]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=231]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=698]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=231]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=232]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=242]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=730]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=242]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=243]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=762]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=778]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=253]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=254]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=794]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=802]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=818]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=264]: SELL → SELL
- PPO observado [player_2_log.json seq=265]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=276]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=826]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=276]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=287]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=850]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=866]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=287]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=288]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=298]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=881]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=888]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=895]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=298]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=299]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=309]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=907]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=922]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=309]: SELL → SELL
- PPO observado [player_2_log.json seq=310]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 29 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:29:120:native:Enfeitiçador:41,11,28,20,3,55,30@2, native-candidate-set:v1:1:1:2:10:native:Defendente:5,6,30,37,23,46@1
- Strategic Planner [shadow_planning seq=320]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=927]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=932]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=942]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=932]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=320]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=321]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:29:120:native:Enfeitiçador:41,11,28,20,3,55,30@2
- Strategic Planner [shadow_planning seq=331]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=947]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=952]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=962]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=331]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=332]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:29:120:native:Enfeitiçador:41,11,28,20,3,55,30@2
- Strategic Planner [shadow_planning seq=342]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=967]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=967]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=972]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=977]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=342]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 32 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:29:120:native:Enfeitiçador:41,11,28,20,3,55,30@2, native-candidate-set:v1:1:1:32:131:native:Florescer:56,26,41,36,3,51,66,13@3
- Strategic Planner [shadow_planning seq=352]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=981]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=985]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=993]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=985]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=989]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=993]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=352]: SELL → SELL
- PPO observado [player_2_log.json seq=353]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:32:131:native:Florescer:56,26,41,36,3,51,66,13@3
- Strategic Planner [shadow_planning seq=363]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=997]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=997]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1001]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1005]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=363]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=364]: BUY → BUY_UNIT
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 3 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=35]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=51]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=59]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=83]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=99]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=16]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=17]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=27]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=107]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=123]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=131]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=27]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=29]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=147]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=163]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=39]: SELL → SELL
- PPO observado [player_3_log.json seq=40]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=41]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=187]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=195]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=203]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=51]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=52]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=62]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=219]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=227]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=62]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=64]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=74]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=251]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=267]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=74]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=75]: SELL → SELL
- PPO observado [player_3_log.json seq=77]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=291]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=291]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=299]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=87]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=315]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=331]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=97]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=98]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=99]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=109]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=355]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=387]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=109]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=110]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=111]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 4 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:51:native:Lunar:29,43,55,68@2, native-candidate-set:v1:1:2:3:14:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=121]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=395]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=403]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=411]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=121]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:51:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=131]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=419]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=443]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=131]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=132]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:51:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=142]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=451]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=475]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=142]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=143]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:51:native:Lunar:29,43,55,68@2, native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=153]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=483]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=491]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=153]: SELL → SELL
- PPO observado [player_3_log.json seq=154]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=539]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=164]: SELL → SELL
- PPO observado [player_3_log.json seq=165]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=175]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=547]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=571]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=563]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=175]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=176]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=186]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=579]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=603]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=186]: SELL → SELL
- PPO observado [player_3_log.json seq=187]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=197]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=611]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=627]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=611]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=197]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=207]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=635]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=643]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=207]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=208]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=667]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=675]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=218]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=219]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:62:native:Primordial:52,40,69,49@3, native-candidate-set:v1:1:2:21:89:native:Florescer:56,26,41,36,3,51,66,13@4
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=699]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=707]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=723]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=229]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=230]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:89:native:Florescer:56,26,41,36,3,51,66,13@4
- Strategic Planner [shadow_planning seq=240]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=731]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=240]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=241]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:89:native:Florescer:56,26,41,36,3,51,66,13@4
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=763]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=251]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=252]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:89:native:Florescer:56,26,41,36,3,51,66,13@4
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=795]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=819]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=262]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=263]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 4 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:89:native:Florescer:56,26,41,36,3,51,66,13@4, native-candidate-set:v1:1:2:25:105:native:Primordial:40,52,69,49@5
- Strategic Planner [shadow_planning seq=273]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=827]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=835]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=843]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=835]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=273]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:25:105:native:Primordial:40,52,69,49@5
- Strategic Planner [shadow_planning seq=283]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=851]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=859]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=867]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=283]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=284]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:25:105:native:Primordial:40,52,69,49@5
- Strategic Planner [shadow_planning seq=294]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=882]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=889]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=896]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=294]: SELL → SELL
- PPO observado [player_3_log.json seq=295]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:25:105:native:Primordial:40,52,69,49@5, native-candidate-set:v1:1:2:28:116:native:Florescer:36,56,26,41,3,66,51,13@6
- Strategic Planner [shadow_planning seq=305]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=908]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=913]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=923]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=913]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=923]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=305]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=306]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:28:116:native:Florescer:36,56,26,41,3,66,51,13@6
- Strategic Planner [shadow_planning seq=316]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=928]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=316]: SELL → SELL
- PPO observado [player_3_log.json seq=317]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:28:116:native:Florescer:36,56,26,41,3,66,51,13@6
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=948]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=953]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=958]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=963]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=327]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=328]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 31 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:28:116:native:Florescer:36,56,26,41,3,66,51,13@6
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=968]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=978]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=968]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=973]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=978]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=338]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:28:116:native:Florescer:36,56,26,41,3,66,51,13@6
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=982]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=994]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=990]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=994]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=348]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=349]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:28:116:native:Florescer:36,56,26,41,3,66,51,13@6, native-candidate-set:v1:1:2:33:135:native:Enfeitiçador:41,20,28,3,11,55,30@7
- Strategic Planner [shadow_planning seq=359]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=998]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1002]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1002]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1006]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1009]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=359]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=360]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:33:135:native:Enfeitiçador:41,20,28,3,11,55,30@7
- Strategic Planner [shadow_planning seq=370]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1011]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1013]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1015]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1017]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=370]: SELL → SELL
- PPO observado [player_3_log.json seq=371]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:33:135:native:Enfeitiçador:41,20,28,3,11,55,30@7
- Strategic Planner [shadow_planning seq=382]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1019]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1021]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1023]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1024]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=382]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=383]: MOVE_BENCH → MOVE
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 4 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=36]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=52]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=60]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=84]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=100]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=16]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=17]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=27]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=108]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=124]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=132]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=27]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=28]: SELL → SELL
- PPO observado [player_4_log.json seq=29]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=148]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=164]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=39]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=40]: SELL → SELL
- PPO observado [player_4_log.json seq=41]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=188]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=196]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=204]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=51]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=52]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=62]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=220]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=228]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=62]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=63]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:7:32:native:Sabugueiro:20,6,12,59,70,14,31,45@1
- Strategic Planner [shadow_planning seq=73]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=252]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=260]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=284]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=268]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=73]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=74]: SELL → SELL
- PPO observado [player_4_log.json seq=75]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:7:32:native:Sabugueiro:20,6,12,59,70,14,31,45@1
- Strategic Planner [shadow_planning seq=85]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=292]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=308]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=292]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=300]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=85]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:7:32:native:Sabugueiro:20,6,12,59,70,14,31,45@1
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=316]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=348]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=332]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=95]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=96]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=97]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:7:32:native:Sabugueiro:20,6,12,59,70,14,31,45@1
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=356]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=388]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=388]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=107]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=108]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=109]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:7:32:native:Sabugueiro:20,6,12,59,70,14,31,45@1
- Strategic Planner [shadow_planning seq=119]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=396]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=412]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=119]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2, native-candidate-set:v1:1:3:7:32:native:Sabugueiro:20,6,12,59,70,14,31,45@1
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=420]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=428]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=129]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=130]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=452]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=476]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=140]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=141]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=151]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=484]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=151]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=152]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=162]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=162]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=163]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=173]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=548]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=173]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=174]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=184]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=580]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=604]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=184]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=185]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=195]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=612]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=612]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=195]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=636]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=660]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=644]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=206]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=668]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=676]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=216]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=217]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=700]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=227]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=228]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=732]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=756]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=238]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=239]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=764]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=249]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=250]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=796]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=820]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=261]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=828]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=844]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=271]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:12:54:native:Florescer:36,56,26,41,3,13,66,51@2
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=852]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=860]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=868]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=281]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_4_log.json seq=282]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 5 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=37]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=53]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=61]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=85]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=101]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=16]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=17]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=27]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=109]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=133]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=141]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=125]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=133]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=27]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=28]: SELL → SELL
- PPO observado [player_5_log.json seq=29]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=149]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=157]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=173]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=165]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=39]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=40]: SELL → SELL
- PPO observado [player_5_log.json seq=41]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=189]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=213]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=197]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=205]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=51]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=52]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=62]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=221]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=245]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=229]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=62]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=63]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=73]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=253]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=269]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=73]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=74]: SELL → SELL
- PPO observado [player_5_log.json seq=75]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=85]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=293]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=309]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=293]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=301]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=85]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=317]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=349]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=333]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=95]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=96]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=97]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=357]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=389]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=389]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=107]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=108]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=109]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=119]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=397]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=119]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=130]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=421]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=130]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=131]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=141]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=453]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=141]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=142]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:14:62:native:Enfeitiçador:41,3,20,28,11,55,30@2, native-candidate-set:v1:1:4:3:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=485]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=493]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=509]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=152]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=153]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:14:62:native:Enfeitiçador:41,3,20,28,11,55,30@2, native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=163]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=533]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=HOLD · contextual=MOVE
- PPO observado [player_5_log.json seq=163]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=164]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=174]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=549]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=573]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=565]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=174]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=175]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=185]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=581]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=185]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=187]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=197]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=613]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=613]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=621]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=629]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=197]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=207]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=637]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=661]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=208]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=669]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=677]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=218]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=219]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=701]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=229]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=230]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=240]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=733]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=240]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=241]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=765]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=773]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=251]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=252]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=797]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=821]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=821]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=262]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=263]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=273]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=829]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=273]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=283]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=853]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=861]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=869]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=283]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=284]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:15:67:native:Florescer:41,13,56,26,3,66,36,51@3
- Strategic Planner [shadow_planning seq=294]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=883]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=883]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=890]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=294]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=295]: SELL → SELL
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 6 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=12) · PPO actions: 5 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=38]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=54]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=2]: SELL → SELL
- PPO observado [player_6_log.json seq=3]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=4]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=5]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=6]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=16]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=62]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=86]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=102]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=16]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=17]: SELL → SELL
- PPO observado [player_6_log.json seq=18]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=19]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=29]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=110]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=126]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=134]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=29]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=30]: SELL → SELL
- PPO observado [player_6_log.json seq=31]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=41]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=150]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=166]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=41]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=42]: SELL → SELL
- PPO observado [player_6_log.json seq=43]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=53]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=190]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=198]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=206]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=53]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=54]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=222]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=230]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=246]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=230]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=65]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=75]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=254]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=286]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=270]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=75]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=76]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=77]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=294]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=294]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=302]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=87]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=318]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=334]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=97]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=98]: SELL → SELL
- PPO observado [player_6_log.json seq=99]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=109]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=358]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=390]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=109]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=110]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=111]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=121]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=398]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=121]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=131]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=422]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=446]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=131]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=132]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=142]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=454]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=478]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=142]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=143]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=153]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=486]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=153]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=154]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:5:6:29:native:Caçador:16,39,56,52,9@1
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=526]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=542]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=164]: SELL → SELL
- PPO observado [player_6_log.json seq=165]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=175]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=550]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=566]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=175]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=176]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=186]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=582]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=186]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=187]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=197]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=614]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=614]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=630]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=197]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=207]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=638]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=646]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=662]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=207]: SELL → SELL
- PPO observado [player_6_log.json seq=208]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=670]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=218]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=219]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=702]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=726]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=230]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=240]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=734]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=240]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=241]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:66:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=766]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=774]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=790]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=774]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=782]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=251]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=252]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=798]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=822]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=262]: SELL → SELL
- PPO observado [player_6_log.json seq=263]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=273]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=830]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=830]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=273]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=283]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=854]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=862]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=870]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=283]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=284]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=294]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=884]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=891]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=294]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=295]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=305]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=909]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=924]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=305]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=306]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 29 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:23:97:native:Florescer:56,26,41,3,13,66,36,51@3, native-candidate-set:v1:1:5:29:121:native:Enfeitiçador:41,28,20,3,11,55,30@4
- Strategic Planner [shadow_planning seq=316]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=929]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=939]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=944]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=934]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=316]: SELL → SELL
- PPO observado [player_6_log.json seq=317]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:121:native:Enfeitiçador:41,28,20,3,11,55,30@4
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=949]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=954]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=959]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=964]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=327]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=328]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 31 (same_player_round)
- Strategic reviews únicos: 4 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:121:native:Enfeitiçador:41,28,20,3,11,55,30@4, native-candidate-set:v1:1:5:31:128:native:Primordial:40,52,49,69@5
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=969]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=974]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=979]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=969]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=974]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=979]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=338]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:31:128:native:Primordial:40,52,49,69@5
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=983]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=991]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=995]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=348]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=349]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:31:128:native:Primordial:40,52,49,69@5
- Strategic Planner [shadow_planning seq=359]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=999]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=999]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1003]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1007]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=359]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=360]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=3 (correlação, não causalidade)

### Jogador 7 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=39]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=55]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=63]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=79]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=87]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=103]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=16]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=17]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=27]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=111]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=119]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=127]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=135]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=27]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=29]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=151]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=183]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=167]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=41]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=191]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=199]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=207]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=51]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=52]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=62]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=223]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=247]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=231]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=62]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=63]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=73]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=255]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=271]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=73]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=74]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=75]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=85]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=295]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=295]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=303]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=85]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=319]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=351]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=335]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=95]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=96]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=97]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=359]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=391]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=391]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=107]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=108]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=109]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=119]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=399]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=119]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=423]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=447]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=130]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=455]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=479]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=140]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=141]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=151]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=487]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=151]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=152]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=162]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=162]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=163]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=173]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=551]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=173]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=174]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=184]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=583]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=184]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=185]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=196]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=615]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=615]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=631]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=196]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=639]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=206]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=207]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=217]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=671]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=217]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=218]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=228]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=703]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=727]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=228]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=229]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=239]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=735]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=239]: SELL → SELL
- PPO observado [player_7_log.json seq=240]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=250]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=767]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=775]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=783]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=250]: REROLL → REROLL
- PPO observado [player_7_log.json seq=252]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=799]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=815]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=823]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=262]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=263]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=273]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=831]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=273]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:108:native:Florescer:56,26,41,3,36,66,51,13@2, native-candidate-set:v1:1:6:2:10:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=283]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=855]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=863]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=878]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=863]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=871]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=283]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=284]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:108:native:Florescer:56,26,41,3,36,66,51,13@2
- Strategic Planner [shadow_planning seq=294]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=885]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=905]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=905]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=294]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=295]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:108:native:Florescer:56,26,41,3,36,66,51,13@2
- Strategic Planner [shadow_planning seq=305]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=910]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=925]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=920]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=925]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=305]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=306]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:108:native:Florescer:56,26,41,3,36,66,51,13@2
- Strategic Planner [shadow_planning seq=316]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=930]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=316]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=317]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:108:native:Florescer:56,26,41,3,36,66,51,13@2
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=950]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=955]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=960]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=965]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=327]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=328]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:108:native:Florescer:56,26,41,3,36,66,51,13@2
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=970]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=970]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=975]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=338]: MOVE_BENCH → MOVE
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 8 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 3 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=40]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=56]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=3]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=14]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=64]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=88]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=104]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=16]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=17]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=27]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=112]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=128]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=136]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=27]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=28]: SELL → SELL
- PPO observado [player_8_log.json seq=29]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=152]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=160]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=184]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=168]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=39]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=40]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=41]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=192]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=216]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=200]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=208]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=51]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=52]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=62]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=224]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=232]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=62]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=63]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=73]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=256]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=272]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=73]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=74]: SELL → SELL
- PPO observado [player_8_log.json seq=75]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=85]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=296]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=296]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=85]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=320]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=336]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=95]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=96]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=97]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=360]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=392]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=107]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=108]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=109]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=119]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=400]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=119]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=424]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=129]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=130]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=456]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=140]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=141]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=151]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=488]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=151]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=152]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=162]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=162]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=163]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=173]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=552]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=173]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=174]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=184]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=584]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=184]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=185]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=195]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=616]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=616]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=632]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=195]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=640]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=648]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=664]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=205]: SELL → SELL
- PPO observado [player_8_log.json seq=206]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:85:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:4:20:native:Lutador:4,8,34,14,51,59@1
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=672]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=680]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=216]: SELL → SELL
- PPO observado [player_8_log.json seq=217]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:85:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:21:90:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=704]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=720]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=728]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=227]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=228]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:90:native:Caçador:52,39,56,16,9@3, native-candidate-set:v1:1:7:22:95:native:Primordial:52,40,69,49@4
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=736]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=760]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=238]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=239]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:22:95:native:Primordial:52,40,69,49@4
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=768]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=776]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=784]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=249]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=250]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:24:100:native:Caçador:52,9,56,16,39@5
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=800]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=824]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=261]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:24:100:native:Caçador:52,9,56,16,39@5, native-candidate-set:v1:1:7:25:105:native:Primordial:52,40,69,49@6
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=832]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=840]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=832]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=271]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:25:105:native:Primordial:52,40,69,49@6, native-candidate-set:v1:1:7:26:110:native:Caçador:52,16,56,39,9@7
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=856]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=879]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=864]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=281]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=282]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:26:110:native:Caçador:52,16,56,39,9@7
- Strategic Planner [shadow_planning seq=292]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=886]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=886]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=893]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=292]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=293]: MOVE_BENCH → MOVE
- Outcome observado: placement=6 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação com PPO usa a ação observada no log e a recomendação temporalmente mais próxima no mesmo jogador/round.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
