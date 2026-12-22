<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: c1e7d2f7-5dc6-40dc-9d58-542160b61762
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 41 / 7
- Último step concluído: 136
- Jogadores ainda vivos: 2

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 256

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1063 | sim |
| Economic Controller | 753 | sim |
| Economy evidence records | 1063 | sim |
| Economy evidence valid | 897 | sim |
| Board evidence records | 1063 | sim |
| Board evidence valid | 897 | sim |
| Item evidence records | 1063 | sim |
| Item evidence valid | 897 | sim |
| Unit Priority | 1063 | sim |
| Lineup Planner | 1063 | sim |
| Composition Intelligence | 1063 | sim |
| Action Evaluator baseline | 753 | sim |
| Contextual Action Evaluator | 753 | sim |
| Ações PPO observadas | 792 | sim |
| Outcomes | 256 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 897
- Divergências baseline × contextual nesses snapshots: 184
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 761.
- Pares contexto/ação com identidade exata: 761.
- Pares exatos com Evaluator disponível: 541.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 395 | 175 | 220 | 366 |
| Contextual | 494 | 216 | 278 | 267 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 792 |
| Contextual | 0 | 0 | 0 | 792 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 1 | 174 | 220 | 366 |
| Contextual | 21 | 195 | 278 | 267 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |

#### Exemplos — Contextual

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |

## Timeline correlacionada

### Jogador 1 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=9]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=17]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=25]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=3]: PASS → HOLD
- PPO observado [player_1_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=33]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=49]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=57]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=15]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=65]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=73]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=81]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=25]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=97]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=105]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=113]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=121]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=37]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=38]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=47]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=129]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=153]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=145]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=153]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=48]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=49]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=58]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=161]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=185]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=185]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=59]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=60]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=69]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=193]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=201]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=217]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=69]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=70]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=71]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=80]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=225]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=233]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=249]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=80]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=81]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=257]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=265]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=289]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=297]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=105]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=321]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=345]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=329]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=114]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=116]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=353]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=377]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=361]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=125]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=126]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=127]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=385]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=136]: SELL → SELL
- PPO observado [player_1_log.json seq=138]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=139]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=417]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=441]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=148]: SELL → SELL
- PPO observado [player_1_log.json seq=149]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=150]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=449]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=473]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=159]: SELL → SELL
- PPO observado [player_1_log.json seq=160]: SELL → SELL
- PPO observado [player_1_log.json seq=161]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=481]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=505]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=170]: SELL → SELL
- PPO observado [player_1_log.json seq=172]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=182]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=183]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=184]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=545]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=561]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=193]: SELL → SELL
- PPO observado [player_1_log.json seq=194]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=577]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=204]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=206]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=609]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=215]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=217]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=218]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=641]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=665]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=227]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=228]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=229]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=671]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=677]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=238]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=239]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=240]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=695]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=701]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=249]: SELL → SELL
- PPO observado [player_1_log.json seq=250]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=251]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=719]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=731]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=260]: SELL → SELL
- PPO observado [player_1_log.json seq=261]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=262]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=263]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=272]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=749]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=761]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=767]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=272]: SELL → SELL
- PPO observado [player_1_log.json seq=274]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=773]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=284]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=286]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=295]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=796]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=295]: SELL → SELL
- PPO observado [player_1_log.json seq=296]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=297]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=298]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=307]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=821]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=307]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=308]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=310]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=319]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=841]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=851]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=319]: SELL → SELL
- PPO observado [player_1_log.json seq=321]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=322]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=331]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=861]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=866]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=871]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=331]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=332]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=333]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=342]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=881]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=891]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=896]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=342]: PASS → HOLD
- PPO observado [player_1_log.json seq=343]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=352]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=906]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=921]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=352]: PASS → HOLD
- PPO observado [player_1_log.json seq=353]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=926]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=931]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=362]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=363]: PASS → HOLD
- PPO observado [player_1_log.json seq=365]: PASS → HOLD
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 2 · round 1 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=26]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=10]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=18]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=26]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=3]: PASS → HOLD
- PPO observado [player_2_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=34]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=50]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=58]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=66]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=74]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=82]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=98]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=106]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=114]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=122]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=130]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=146]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=154]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=48]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=162]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=186]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=186]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=58]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=194]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=202]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=218]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=69]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=226]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=250]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=79]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=81]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=258]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=282]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=266]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=290]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=314]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=298]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=104]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=322]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=346]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=330]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=113]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=114]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=115]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=354]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=378]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=362]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=124]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=125]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=126]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=386]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=410]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=135]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=136]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=137]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=418]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=442]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=146]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=147]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=148]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=450]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=474]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=474]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=157]: SELL → SELL
- PPO observado [player_2_log.json seq=158]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=159]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=482]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=506]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=168]: SELL → SELL
- PPO observado [player_2_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=170]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=538]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=179]: SELL → SELL
- PPO observado [player_2_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=182]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=546]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=570]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=191]: SELL → SELL
- PPO observado [player_2_log.json seq=192]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=193]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=578]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=602]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=202]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=203]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=204]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=213]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=610]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=634]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=213]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=214]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=215]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=224]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=642]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=666]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=666]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=224]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=225]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=226]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=672]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=690]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=236]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=237]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=696]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=714]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=702]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=720]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=744]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=732]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=257]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=259]: PASS → HOLD
- PPO observado [player_2_log.json seq=260]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=750]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=762]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=768]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=269]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=270]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=271]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=774]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=792]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=280]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=281]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=282]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=797]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=817]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=291]: SELL → SELL
- PPO observado [player_2_log.json seq=292]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=293]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=294]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=822]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=832]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=303]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=304]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=305]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=842]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=857]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=314]: SELL → SELL
- PPO observado [player_2_log.json seq=315]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=316]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=325]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=862]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=867]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=325]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=326]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=327]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=336]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=882]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=336]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=337]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=338]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=339]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=907]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=922]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=348]: SELL → SELL
- PPO observado [player_2_log.json seq=349]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=350]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=359]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=927]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=946]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=359]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=360]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=361]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=362]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=371]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=949]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=961]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=955]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=958]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=961]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=371]: PASS → HOLD
- PPO observado [player_2_log.json seq=372]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=381]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=964]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=970]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=973]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=976]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=381]: PASS → HOLD
- PPO observado [player_2_log.json seq=382]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 36 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1, native-candidate-set:v1:1:1:36:148:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=391]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=979]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=982]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=991]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=985]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=988]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=991]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=391]: PASS → HOLD
- PPO observado [player_2_log.json seq=392]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:36:148:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=401]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=994]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1003]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1006]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=401]: PASS → HOLD
- PPO observado [player_2_log.json seq=402]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:36:148:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=411]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1009]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1015]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1018]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1021]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=411]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=412]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=413]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=414]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:36:148:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=423]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1024]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1030]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1033]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1036]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=423]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=424]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=425]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=426]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:36:148:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=435]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1039]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1045]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1048]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1051]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=435]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=436]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=437]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=438]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:36:148:native:Lunar:29,43,55,68@2
- Strategic Planner [shadow_planning seq=447]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1053]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1059]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1061]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1063]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=447]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=448]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=449]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=450]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=451]: PASS → HOLD
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 3 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=11]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=19]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=27]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=3]: PASS → HOLD
- PPO observado [player_3_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=35]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=59]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=51]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=59]: baseline=HOLD · contextual=MOVE
- PPO observado [player_3_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=67]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=75]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=83]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=99]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=107]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=115]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=123]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=131]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=155]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=147]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=155]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=48]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=49]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=58]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=163]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=187]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=60]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=61]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=70]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=195]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=219]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=203]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=219]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=70]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=71]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=72]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=81]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=227]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=251]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=81]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=82]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=83]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=92]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=259]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=283]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=267]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=92]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=93]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=94]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=291]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=299]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=103]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=105]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=323]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=331]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=114]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=116]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=355]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=363]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=125]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=127]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=128]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=137]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=387]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=137]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=138]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=139]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=419]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=427]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=443]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=443]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=148]: SELL → SELL
- PPO observado [player_3_log.json seq=150]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=151]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=160]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=451]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=475]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=160]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=161]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=162]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=483]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=171]: SELL → SELL
- PPO observado [player_3_log.json seq=172]: SELL → SELL
- PPO observado [player_3_log.json seq=174]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=539]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=183]: SELL → SELL
- PPO observado [player_3_log.json seq=184]: SELL → SELL
- PPO observado [player_3_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=547]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=563]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=194]: SELL → SELL
- PPO observado [player_3_log.json seq=195]: SELL → SELL
- PPO observado [player_3_log.json seq=196]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=579]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=205]: SELL → SELL
- PPO observado [player_3_log.json seq=206]: SELL → SELL
- PPO observado [player_3_log.json seq=207]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=611]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=216]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=217]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=218]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=643]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=651]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=667]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=667]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=227]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=228]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=230]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=239]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=673]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=691]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=239]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=240]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=242]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=697]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=715]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=703]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=251]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=252]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=253]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=721]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=733]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=262]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=263]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=264]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=265]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=751]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=763]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=274]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=275]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=276]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=285]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=775]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=285]: SELL → SELL
- PPO observado [player_3_log.json seq=287]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=288]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=798]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=818]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=818]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=297]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=299]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=300]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=301]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=823]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=310]: SELL → SELL
- PPO observado [player_3_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=313]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=322]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=843]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=322]: SELL → SELL
- PPO observado [player_3_log.json seq=323]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=324]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=333]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=863]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=868]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=333]: SELL → SELL
- PPO observado [player_3_log.json seq=334]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=335]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 31 (same_player_round)
- Strategic reviews únicos: 4 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=344]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=883]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=893]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=903]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=893]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=344]: SELL → SELL
- PPO observado [player_3_log.json seq=345]: SELL → SELL
- PPO observado [player_3_log.json seq=346]: SELL → SELL
- PPO observado [player_3_log.json seq=347]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=356]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=908]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=923]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=913]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=923]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=356]: SELL → SELL
- PPO observado [player_3_log.json seq=357]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=358]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 4 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,3,36,66,13@3
- Strategic Planner [shadow_planning seq=367]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=928]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=367]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=368]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=369]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=371]: PASS → HOLD
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 4 · round 1 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=28]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=12]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=20]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=28]: baseline=HOLD · contextual=MOVE
- PPO observado [player_4_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=3]: PASS → HOLD
- PPO observado [player_4_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=36]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=52]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=60]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=68]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=76]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=84]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=100]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=108]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=116]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=124]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=132]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=156]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=148]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=156]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=48]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=164]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=188]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=196]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=204]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=220]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=69]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=228]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=252]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=79]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=81]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=260]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=284]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=268]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=292]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=300]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=105]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=324]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=332]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=114]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=115]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=118]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=356]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=127]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=128]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=129]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=388]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=138]: PASS → HOLD
- PPO observado [player_4_log.json seq=139]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=420]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=444]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=148]: PASS → HOLD
- PPO observado [player_4_log.json seq=149]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=452]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=476]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=476]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=158]: SELL → SELL
- PPO observado [player_4_log.json seq=161]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=162]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=484]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=171]: SELL → SELL
- PPO observado [player_4_log.json seq=172]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=182]: SELL → SELL
- PPO observado [player_4_log.json seq=183]: SELL → SELL
- PPO observado [player_4_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=548]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=194]: SELL → SELL
- PPO observado [player_4_log.json seq=196]: SELL → SELL
- PPO observado [player_4_log.json seq=197]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=580]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=604]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=206]: SELL → SELL
- PPO observado [player_4_log.json seq=207]: SELL → SELL
- PPO observado [player_4_log.json seq=208]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=217]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=612]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=217]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=218]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=220]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=644]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=668]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=230]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=232]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=241]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=674]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=241]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=242]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=244]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=698]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=704]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=253]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=256]: SELL → SELL
- PPO observado [player_4_log.json seq=258]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=267]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=722]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=746]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=734]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=267]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=268]: SELL → SELL
- PPO observado [player_4_log.json seq=270]: SELL → SELL
- PPO observado [player_4_log.json seq=272]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=752]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=764]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=281]: SELL → SELL
- PPO observado [player_4_log.json seq=282]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=283]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=292]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=776]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=776]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=782]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=292]: SELL → SELL
- PPO observado [player_4_log.json seq=293]: SELL → SELL
- PPO observado [player_4_log.json seq=295]: PASS → HOLD
- Outcome observado: placement=6 (correlação, não causalidade)

### Jogador 5 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=13]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=21]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=29]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=3]: PASS → HOLD
- PPO observado [player_5_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=37]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=61]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=53]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=61]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=69]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=93]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=77]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=85]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=101]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=109]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=117]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=125]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=133]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=157]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=149]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=157]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=48]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=165]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=189]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=189]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=58]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=197]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=205]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=221]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=68]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=69]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=229]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=253]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=253]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=81]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=261]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=285]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=269]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=92]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=293]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=317]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=301]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=101]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=104]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=325]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=349]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=333]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=113]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=114]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=115]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=357]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=124]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=125]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=126]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=389]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=135]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=136]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=137]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=421]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=445]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=146]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=147]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=148]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=453]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=477]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=157]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=159]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=160]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=485]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=509]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=169]: SELL → SELL
- PPO observado [player_5_log.json seq=171]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=172]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=541]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=181]: SELL → SELL
- PPO observado [player_5_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=549]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=565]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=192]: SELL → SELL
- PPO observado [player_5_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=194]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=203]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=581]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=203]: SELL → SELL
- PPO observado [player_5_log.json seq=204]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=205]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=214]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=613]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=621]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=629]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=214]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=215]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=216]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=225]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=645]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=661]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=225]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=226]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=228]: PASS → HOLD
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 6 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=14]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=22]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=30]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=3]: PASS → HOLD
- PPO observado [player_6_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=38]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=62]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=54]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=62]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=70]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=78]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=86]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=102]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=126]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=110]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=118]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=126]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=134]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=150]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=158]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=48]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=166]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=190]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=190]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=58]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=198]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=222]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=206]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=222]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=70]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=71]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=80]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=230]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=254]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=81]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=262]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=286]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=270]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=294]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=302]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=104]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=326]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=350]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=334]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=113]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=114]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=115]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=358]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=382]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=366]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=124]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=125]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=126]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=390]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=414]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=135]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=136]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=137]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=422]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=446]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=146]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=147]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=148]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=454]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=478]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=478]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=158]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=159]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=486]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=170]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=179]: SELL → SELL
- PPO observado [player_6_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=182]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=550]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=574]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=566]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=191]: SELL → SELL
- PPO observado [player_6_log.json seq=192]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=193]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=582]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=606]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=202]: SELL → SELL
- PPO observado [player_6_log.json seq=203]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=204]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2, native-candidate-set:v1:1:5:2:8:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=213]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=614]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=630]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=638]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=630]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=213]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=214]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=215]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=224]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=646]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=669]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=662]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=669]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=224]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=225]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=226]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=675]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=693]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=235]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=236]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=237]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=699]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=246]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=723]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=747]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=735]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=257]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=259]: PASS → HOLD
- PPO observado [player_6_log.json seq=260]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=753]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=765]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=269]: SELL → SELL
- PPO observado [player_6_log.json seq=270]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=271]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=777]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=783]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=280]: SELL → SELL
- PPO observado [player_6_log.json seq=281]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=282]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=799]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=819]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=291]: SELL → SELL
- PPO observado [player_6_log.json seq=292]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=293]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=294]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=824]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=303]: SELL → SELL
- PPO observado [player_6_log.json seq=304]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=305]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 29 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2, native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=844]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=849]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=859]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=849]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=859]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=314]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=315]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=316]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=325]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=864]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=869]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=325]: SELL → SELL
- PPO observado [player_6_log.json seq=326]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=327]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=336]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=884]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=894]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=336]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=337]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=338]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=339]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=909]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=924]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=924]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=348]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=349]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=350]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=359]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=929]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=947]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=359]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=360]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=361]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=362]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=371]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=950]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=959]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=962]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=371]: SELL → SELL
- PPO observado [player_6_log.json seq=372]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=373]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=374]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=383]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=965]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=971]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=974]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=977]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=383]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=384]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=385]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=386]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=395]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=980]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=989]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=992]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=395]: SELL → SELL
- PPO observado [player_6_log.json seq=396]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=397]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=398]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=407]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=995]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1001]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1004]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1007]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=407]: SELL → SELL
- PPO observado [player_6_log.json seq=408]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=409]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=410]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=419]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1010]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1016]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1019]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1022]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=419]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=420]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=422]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=423]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=432]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1025]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1031]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1034]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1037]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=432]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=434]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=435]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=436]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 4 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:29:116:native:Enfeitiçador:41,20,28,3,11,55,30@3
- Strategic Planner [shadow_planning seq=445]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1040]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1043]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1046]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1049]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=445]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=446]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=447]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=449]: PASS → HOLD
- Outcome observado: placement=3 (correlação, não causalidade)

### Jogador 7 · round 1 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=31]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=15]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=23]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=31]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=3]: PASS → HOLD
- PPO observado [player_7_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=39]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=47]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=55]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=63]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=71]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=95]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=79]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=87]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=103]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=127]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=111]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=119]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=127]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=135]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=151]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=159]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=48]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=167]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=191]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=58]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=199]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=223]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=207]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=223]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=69]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=231]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=255]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=79]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=81]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=263]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=271]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=91]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=295]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=303]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=104]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=327]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=335]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=113]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=114]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=115]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=359]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=367]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=124]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=126]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=127]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=391]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=136]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=137]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=138]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=423]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=447]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=147]: SELL → SELL
- PPO observado [player_7_log.json seq=149]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=150]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=455]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=479]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=159]: SELL → SELL
- PPO observado [player_7_log.json seq=160]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=161]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=487]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=170]: SELL → SELL
- PPO observado [player_7_log.json seq=171]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=172]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=181]: SELL → SELL
- PPO observado [player_7_log.json seq=182]: SELL → SELL
- PPO observado [player_7_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=551]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=192]: SELL → SELL
- PPO observado [player_7_log.json seq=194]: SELL → SELL
- PPO observado [player_7_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=583]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=204]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=206]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=615]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=631]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=639]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=215]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=216]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=217]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=647]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=226]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=227]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=229]: PASS → HOLD
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 8 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=16]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=24]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=32]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=3]: PASS → HOLD
- PPO observado [player_8_log.json seq=4]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=13]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=40]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=56]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=64]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=15]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=72]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=80]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=88]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=26]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=104]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=128]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=112]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=120]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=128]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=36]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=37]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=136]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=160]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=152]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=160]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=47]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=48]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=168]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=192]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=192]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=58]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=200]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=208]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=224]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=69]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=232]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=256]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=79]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=81]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=264]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=272]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=90]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=296]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=104]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=328]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=336]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=113]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=116]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=360]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=368]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=125]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=127]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=128]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=137]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=392]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=137]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=138]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=139]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=424]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=148]: SELL → SELL
- PPO observado [player_8_log.json seq=150]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=151]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=160]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=456]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=464]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=160]: SELL → SELL
- PPO observado [player_8_log.json seq=162]: SELL → SELL
- PPO observado [player_8_log.json seq=163]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=172]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=488]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=512]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=172]: SELL → SELL
- PPO observado [player_8_log.json seq=173]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=174]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=183]: SELL → SELL
- PPO observado [player_8_log.json seq=185]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=186]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=195]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=552]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=576]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=195]: SELL → SELL
- PPO observado [player_8_log.json seq=196]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=197]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=584]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=608]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=206]: SELL → SELL
- PPO observado [player_8_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=208]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:78:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=217]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=616]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=624]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=640]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=632]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=640]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=217]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=218]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=219]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:78:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=228]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=648]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=664]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=664]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=670]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=228]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=230]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=239]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=676]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=239]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=240]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=241]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=250]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=700]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=250]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=252]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=253]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=724]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=736]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=262]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=263]: SELL → SELL
- PPO observado [player_8_log.json seq=264]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_8_log.json seq=265]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=754]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=766]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=274]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=276]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=277]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3, native-candidate-set:v1:1:7:26:103:native:Primordial:52,40,69,49@4
- Strategic Planner [shadow_planning seq=286]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=778]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=784]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=795]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=784]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=286]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=287]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=288]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:26:103:native:Primordial:52,40,69,49@4, native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=800]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=810]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=815]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=297]: SELL → SELL
- PPO observado [player_8_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=299]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=300]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=309]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=825]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=830]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=835]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=309]: SELL → SELL
- PPO observado [player_8_log.json seq=310]: SELL → SELL
- PPO observado [player_8_log.json seq=312]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=321]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=845]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=860]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=850]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=860]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=321]: SELL → SELL
- PPO observado [player_8_log.json seq=323]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=324]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=333]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=865]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=880]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=870]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=333]: SELL → SELL
- PPO observado [player_8_log.json seq=334]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=335]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=344]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=885]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=895]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=905]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=344]: SELL → SELL
- PPO observado [player_8_log.json seq=345]: SELL → SELL
- PPO observado [player_8_log.json seq=346]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_8_log.json seq=347]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=356]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=910]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=920]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=925]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=356]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=357]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=358]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=367]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=930]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=948]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=948]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=367]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_8_log.json seq=368]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=369]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=370]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=379]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=951]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=963]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=960]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=963]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=379]: PASS → HOLD
- PPO observado [player_8_log.json seq=380]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=389]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=966]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=972]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=975]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=978]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=389]: PASS → HOLD
- PPO observado [player_8_log.json seq=390]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 36 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=399]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=981]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=993]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=990]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=993]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=399]: PASS → HOLD
- PPO observado [player_8_log.json seq=400]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 37 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=409]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=996]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1008]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1002]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1005]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1008]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=409]: PASS → HOLD
- PPO observado [player_8_log.json seq=410]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=419]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1011]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1017]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1020]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1023]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=419]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=420]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=421]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=422]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 39 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=431]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1026]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1038]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1032]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1035]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1038]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=431]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=432]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=433]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=435]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 40 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=444]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1041]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1052]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1047]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1050]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1052]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=444]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_8_log.json seq=445]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=446]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=447]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 5 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:108:native:Caçador:52,39,16,56,9@5
- Strategic Planner [shadow_planning seq=456]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1054]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1058]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1060]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1062]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=456]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=458]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=459]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=460]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=462]: PASS → HOLD
- Outcome observado: placement=2 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
