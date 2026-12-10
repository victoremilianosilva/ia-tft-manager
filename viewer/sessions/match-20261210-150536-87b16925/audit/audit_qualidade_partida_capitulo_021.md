<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: 87b16925-fb40-4c35-8eb3-8004271b8e79
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 41 / 7
- Último step concluído: 156
- Jogadores ainda vivos: 3

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 252

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1157 | sim |
| Economic Controller | 155 | sim |
| Economy evidence records | 1157 | sim |
| Economy evidence valid | 298 | sim |
| Board evidence records | 1157 | sim |
| Board evidence valid | 298 | sim |
| Item evidence records | 1157 | sim |
| Item evidence valid | 298 | sim |
| Unit Priority | 1157 | sim |
| Lineup Planner | 1157 | sim |
| Composition Intelligence | 1157 | sim |
| Action Evaluator baseline | 155 | sim |
| Contextual Action Evaluator | 155 | sim |
| Ações PPO observadas | 657 | sim |
| Outcomes | 252 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 298
- Divergências baseline × contextual nesses snapshots: 28
- Registros sem versão (legado): 0
- Schemas incompatíveis: 1157
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 156.
- Pares contexto/ação com identidade exata: 114.
- Pares exatos com Evaluator disponível: 114.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 34 | 18 | 16 | 122 |
| Contextual | 106 | 19 | 87 | 50 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 657 |
| Contextual | 0 | 0 | 0 | 657 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 18 | 16 | 122 |
| Contextual | 1 | 18 | 87 | 50 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY_XP | BUY_XP | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY_XP | BUY_XP | 5 | DEPLOY_OR_MOVE | incompatible |

#### Exemplos — Contextual

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| BUY_XP | BUY_XP | 1 | BUY_UNIT | incompatible |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BENCH | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |

## Timeline correlacionada

### Jogador 1 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=9]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=17]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=25]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=49]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=57]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=65]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=81]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=97]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=26]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=105]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=121]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=129]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=37]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=38]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=145]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=161]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=48]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=49]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=50]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=185]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=201]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=217]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=60]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=61]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=62]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=225]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=249]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=257]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=72]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=73]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=74]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=265]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=289]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=84]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=85]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=297]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=321]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=329]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=95]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=96]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=97]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=337]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=353]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=361]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=108]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=369]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=385]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=118]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=119]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=401]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=417]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=130]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=433]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=449]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=141]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=142]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=473]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=154]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=545]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=165]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=166]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=553]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=577]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=177]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=178]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=593]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=609]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=189]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=625]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=200]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=657]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=673]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=212]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=697]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=729]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=761]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=777]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=793]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=801]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=817]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=824]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=267]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=268]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=859]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=866]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=278]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=279]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=887]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=908]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=289]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=291]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=301]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=920]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=930]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=301]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=302]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=303]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=313]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=945]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=955]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=960]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=965]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=313]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=314]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=315]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=325]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=970]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=980]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=985]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=990]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=325]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=326]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=327]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=337]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=995]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=995]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1005]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=337]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=338]: MOVE_BOARD → MOVE
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 2 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=2]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=10]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=18]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=26]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=50]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=58]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=66]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=82]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=98]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=26]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=106]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=122]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=130]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=38]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=146]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=162]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=48]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=49]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=50]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=186]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=202]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=218]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=60]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=62]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=226]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=250]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=258]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=72]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=73]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=74]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=266]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=290]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=84]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=85]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=298]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=322]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=330]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=95]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=96]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=338]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=354]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=362]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=108]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=370]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=386]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=118]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=119]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=402]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=418]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=130]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=434]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=450]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=142]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=474]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=154]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=546]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=165]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=166]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=554]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=578]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=177]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=178]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=594]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=610]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=189]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=626]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=200]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=658]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=674]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=212]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=698]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=730]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=762]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=778]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=794]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=802]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 3 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=3]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=11]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=19]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=27]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=51]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=59]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=14]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=67]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=83]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=99]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=25]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=107]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=123]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=131]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=37]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=38]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=49]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=147]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=163]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=49]: PASS → HOLD
- PPO observado [player_3_log.json seq=50]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=187]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=203]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=219]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=60]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=62]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=63]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=73]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=227]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=251]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=259]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=73]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=74]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=75]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=85]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=267]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=291]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=85]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=86]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=96]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=299]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=323]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=331]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=96]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=97]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=98]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=108]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=339]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=355]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=363]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=108]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=109]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:48:native:Lunar:29,43,55,68@2, native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1
- Strategic Planner [shadow_planning seq=119]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=371]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=379]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=395]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=387]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=119]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=120]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:48:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=130]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=403]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=419]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=130]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=132]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:48:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=142]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=435]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=451]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=142]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=143]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=144]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:48:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=154]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=475]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=154]: PASS → HOLD
- PPO observado [player_3_log.json seq=155]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:48:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=165]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=547]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=165]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=167]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=168]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:11:48:native:Lunar:29,43,55,68@2, native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=178]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=555]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=563]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=587]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=579]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=178]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=179]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=180]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=190]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=595]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=611]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=190]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=191]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=627]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=643]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=201]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=202]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=659]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=675]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=212]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=213]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=214]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=224]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=699]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=224]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=225]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=731]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=236]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=763]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=247]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=795]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=818]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=257]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=258]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=268]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=825]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=268]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=269]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=270]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=860]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=867]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=280]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=281]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=888]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=909]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=291]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=292]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=293]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=921]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=931]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=303]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=304]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=305]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=315]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=946]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=961]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=966]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=315]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=316]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=317]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=971]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=981]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=991]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=327]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=328]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=329]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=339]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=996]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1001]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1006]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1010]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=340]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1014]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1022]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1026]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1030]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=350]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=351]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=352]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1033]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1039]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1042]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1045]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=362]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=363]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=364]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=374]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1048]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1054]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1057]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1060]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=374]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=375]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=376]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=386]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1063]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1069]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1072]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1075]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=386]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=387]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=388]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=398]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1077]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1083]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1085]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1087]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=398]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=399]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=400]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=401]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=411]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1089]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1095]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1097]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1099]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=411]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=412]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=413]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=414]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=424]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1101]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1107]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1109]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1111]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=424]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=425]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=426]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=427]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=437]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1113]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1119]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1121]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1123]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=437]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=438]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=439]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=440]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=450]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1125]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1129]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1131]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1133]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=450]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=451]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=461]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1135]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1141]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1143]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1145]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=461]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=462]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=463]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=464]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:71:native:Primordial:40,52,49,69@3
- Strategic Planner [shadow_planning seq=474]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1147]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1153]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1155]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1157]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=474]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=475]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=476]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=477]: MOVE_BENCH → MOVE
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 4 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=4]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=12]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=20]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=28]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=52]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=60]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=68]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=84]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=100]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=26]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=108]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=124]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=132]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=38]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=148]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=164]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=48]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=49]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=50]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=188]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=204]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=220]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=60]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=62]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=228]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=252]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=260]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=72]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=73]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=74]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=268]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=292]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=84]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=85]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=300]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=324]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=332]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=95]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=96]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=340]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=356]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=108]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=372]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=388]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=118]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=119]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=404]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=420]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=130]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=436]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=452]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=142]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=476]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=154]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=548]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=165]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=166]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=556]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=580]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=177]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=178]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=596]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=612]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=188]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=189]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=628]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=644]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=200]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=660]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=676]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=212]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=700]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=732]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=764]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=796]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=819]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=826]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=267]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=268]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=861]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=868]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=278]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=279]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=889]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=910]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=289]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=291]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=301]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=922]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=932]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=301]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=302]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=303]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=313]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=947]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=962]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=967]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=313]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=314]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=315]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=325]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=972]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=982]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=992]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=325]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=326]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=327]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=337]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=997]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1002]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1007]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1011]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=337]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=338]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1015]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1019]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1023]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1027]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=348]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=349]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=350]: MOVE_BOARD → MOVE
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 5 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=5]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=13]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=21]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=29]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=53]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=61]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=69]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=85]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=101]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=26]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=109]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=125]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=133]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=38]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=149]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=165]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=48]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=49]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=50]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=189]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=205]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=221]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=60]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=62]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=229]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=253]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=261]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=72]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=73]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=74]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=269]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=293]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=84]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=85]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=301]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=325]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=333]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=95]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=96]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=341]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=357]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=108]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=373]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=389]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=118]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=119]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=405]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=421]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=130]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=437]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=453]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=142]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=477]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=154]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=549]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=165]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=166]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=557]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=581]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=177]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=178]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=597]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=613]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=621]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=189]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=629]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=200]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=661]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=677]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=212]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=701]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=733]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=765]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=773]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=797]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=827]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=267]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=268]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=862]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=869]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=883]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=278]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=279]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=890]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=289]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=291]: MOVE_BOARD → MOVE
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 6 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=6]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=14]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=22]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=30]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=54]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=62]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=14]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=70]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=86]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=102]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=26]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=110]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=126]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=134]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=38]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=150]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=166]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=48]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=49]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=50]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=190]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=206]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=222]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=60]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=62]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=230]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=254]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=262]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=72]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=73]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=74]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=270]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=294]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=84]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=85]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=302]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=326]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=334]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=95]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=96]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=342]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=358]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=366]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=108]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=374]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=390]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=118]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=119]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=406]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=422]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=129]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=130]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=438]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=454]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=140]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=142]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=478]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=154]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=550]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=165]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=166]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=558]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=582]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=177]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=178]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=598]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=614]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=189]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=630]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=646]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=200]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=662]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=211]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=212]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=702]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=726]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=734]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=766]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=774]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=782]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=798]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=821]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=828]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=849]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=267]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=268]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=863]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=870]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=884]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=278]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=279]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=891]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=905]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=289]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=291]: MOVE_BOARD → MOVE
- Outcome observado: placement=6 (correlação, não causalidade)

### Jogador 7 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=7]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=15]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=23]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=31]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=55]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=63]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=71]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=87]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=103]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=26]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=111]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=127]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=135]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=38]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=151]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=167]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=48]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=49]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=50]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=191]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=207]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=223]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=60]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=62]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=231]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=255]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=263]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=72]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=73]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=74]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=271]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=295]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=84]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=85]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=303]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=327]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=335]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=95]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=96]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=343]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=359]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=367]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=107]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=108]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=375]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=391]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=118]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=119]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=407]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=423]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=129]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=130]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=439]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=455]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=140]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=141]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=142]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=479]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=152]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=153]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=154]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=551]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=164]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=165]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=167]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=177]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=559]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=583]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=177]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=178]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=179]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=189]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=599]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=615]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=189]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=190]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=200]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=631]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=639]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=200]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=202]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=663]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=212]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=213]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=214]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=224]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=703]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=727]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=224]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=225]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=735]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=236]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=767]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=775]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=783]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=247]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=799]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=815]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=822]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=257]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=258]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=268]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=829]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=850]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=268]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=269]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=270]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=864]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=871]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=885]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=280]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=281]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=892]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=906]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=913]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=291]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=292]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=293]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=923]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=303]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=304]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=305]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=315]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=948]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=958]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=963]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=968]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=315]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=316]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=317]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=973]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=983]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=988]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=993]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=327]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=328]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=329]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=339]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=998]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1003]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1008]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1012]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=340]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1016]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1024]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1028]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1031]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=350]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=351]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=352]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1034]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1040]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1043]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1046]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=362]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=363]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=364]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=374]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1049]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1055]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1058]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1061]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=374]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=375]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=376]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=386]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1064]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1070]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1073]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1076]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=386]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=387]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=388]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=398]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1078]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1084]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1086]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1088]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=398]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=399]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=400]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=401]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=411]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1090]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1096]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1098]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1100]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=411]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=412]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=413]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=414]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=424]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1102]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1108]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1110]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1112]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=424]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=425]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=426]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=427]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=437]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1114]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1120]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1122]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1124]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=437]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=438]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=439]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=440]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=450]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1126]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1130]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1132]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1134]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=450]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=451]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=452]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=462]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1136]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1142]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1144]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1146]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=462]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=463]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=464]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=465]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=475]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1148]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1152]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1154]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1156]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=475]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=476]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=477]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=478]: MOVE_BENCH → MOVE
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 8 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=8]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=16]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=24]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=32]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=56]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=64]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=72]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=88]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=104]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=24]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=25]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=26]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=36]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=112]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=128]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=136]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=36]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=37]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=38]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=48]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=152]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=168]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=48]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=49]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=50]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=60]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=192]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=208]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=224]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=60]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=61]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=62]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=232]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=256]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=264]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=72]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=73]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=74]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=84]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=272]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=296]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=84]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=85]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=95]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=304]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=328]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=336]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=95]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=96]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=97]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=344]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=360]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=368]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=107]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=108]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:11:47:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=118]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=376]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=400]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=392]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=118]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=119]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:11:47:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=408]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=424]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=129]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=130]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:11:47:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=440]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=472]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=456]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=140]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=141]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=142]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:11:47:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=480]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=512]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=152]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=153]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=154]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:11:47:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=552]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=552]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=164]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=165]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=166]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:11:47:native:Colosso:7,40,72,15,22,42,13@1, native-candidate-set:v1:1:7:16:71:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=560]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=568]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=592]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=584]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=176]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=177]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=178]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:71:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=600]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=616]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=188]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=189]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:71:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=632]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=640]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=648]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=199]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=200]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:71:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=664]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=696]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=210]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=211]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=212]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:71:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:7:20:89:native:Caçador:52,56,16,39,9@3
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=704]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=712]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=728]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=222]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=223]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:89:native:Caçador:52,56,16,39,9@3
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=736]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:89:native:Caçador:52,56,16,39,9@3
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=768]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=792]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=776]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=784]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:89:native:Caçador:52,56,16,39,9@3
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=800]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=823]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=823]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:89:native:Caçador:52,56,16,39,9@3, native-candidate-set:v1:1:7:24:105:native:Primordial:40,52,69,49@4
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=830]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=837]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=851]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=267]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=268]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:24:105:native:Primordial:40,52,69,49@4, native-candidate-set:v1:1:7:25:110:native:Florescer:56,26,41,36,3,66,51,13@5
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=865]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=872]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=886]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=278]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=279]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:25:110:native:Florescer:56,26,41,36,3,66,51,13@5, native-candidate-set:v1:1:7:26:115:native:Primordial:40,52,49,69@6
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=893]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=907]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=919]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=907]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=289]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=290]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=291]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:26:115:native:Primordial:40,52,49,69@6, native-candidate-set:v1:1:7:27:120:native:Lunar:43,29,55,68@7
- Strategic Planner [shadow_planning seq=301]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=924]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=934]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=944]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=934]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=301]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=302]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=303]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:120:native:Lunar:43,29,55,68@7
- Strategic Planner [shadow_planning seq=313]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=949]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=959]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=964]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=969]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=313]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=314]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=315]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:120:native:Lunar:43,29,55,68@7
- Strategic Planner [shadow_planning seq=325]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=974]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=984]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=989]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=994]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=325]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=326]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=327]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:120:native:Lunar:43,29,55,68@7
- Strategic Planner [shadow_planning seq=337]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=999]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1004]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1009]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1013]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=337]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=338]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:120:native:Lunar:43,29,55,68@7
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1017]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1025]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1029]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1032]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=348]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=349]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=350]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 32 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:120:native:Lunar:43,29,55,68@7, native-candidate-set:v1:1:7:32:143:native:Fumegante:43,19,35,10,12@8
- Strategic Planner [shadow_planning seq=360]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1035]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1038]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1047]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1041]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1044]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1047]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=360]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=361]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=362]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:32:143:native:Fumegante:43,19,35,10,12@8
- Strategic Planner [shadow_planning seq=372]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1050]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1056]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1059]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1062]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=372]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_8_log.json seq=373]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=374]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:32:143:native:Fumegante:43,19,35,10,12@8, native-candidate-set:v1:1:7:34:153:native:Florescer:56,26,41,3,13,66,36,51@9
- Strategic Planner [shadow_planning seq=384]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1065]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1068]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1068]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1071]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1074]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=384]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=385]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=386]: PASS → HOLD
- Outcome observado: placement=3 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
