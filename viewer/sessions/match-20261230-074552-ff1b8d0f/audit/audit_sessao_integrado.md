# Índice integrado de auditoria

- Schema do índice: v2
- Match: ff1b8d0f-ccd6-4004-99fd-ca8ef5538d4b
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 42 / 7
- Último step concluído: 134
- IDs declarados vivos no metadado da sessão: 7
- Esta lista é o snapshot de metadados do encerramento; não substitui a reconciliação dos estados terminais por jogador em audit_resultado_sessao.md.

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 253

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1024 | sim |
| Economic Controller | 738 | sim |
| Economy evidence records | 1024 | sim |
| Economy evidence valid | 898 | sim |
| Board evidence records | 1024 | sim |
| Board evidence valid | 898 | sim |
| Item evidence records | 1024 | sim |
| Item evidence valid | 898 | sim |
| Unit Priority | 1024 | sim |
| Lineup Planner | 1024 | sim |
| Composition Intelligence | 1024 | sim |
| Action Evaluator baseline | 738 | sim |
| Contextual Action Evaluator | 738 | sim |
| Ações PPO observadas | 778 | sim |
| Outcomes | 253 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 898
- Divergências baseline × contextual nesses snapshots: 254
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 746.
- Pares contexto/ação com identidade exata: 503.
- Pares exatos com Evaluator disponível: 277.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 194 | 93 | 101 | 552 |
| Contextual | 251 | 145 | 106 | 495 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 778 |
| Contextual | 0 | 0 | 0 | 778 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 93 | 101 | 552 |
| Contextual | 22 | 123 | 106 | 495 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |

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
- PPO observado [player_1_log.json seq=105]: PASS → HOLD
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
- PPO observado [player_1_log.json seq=149]: SELL → SELL
- PPO observado [player_1_log.json seq=150]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=449]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=159]: SELL → SELL
- PPO observado [player_1_log.json seq=161]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=162]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=481]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=171]: SELL → SELL
- PPO observado [player_1_log.json seq=172]: BUY → BUY_UNIT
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
- PPO observado [player_1_log.json seq=182]: SELL → SELL
- PPO observado [player_1_log.json seq=183]: CRAFT_AND_EQUIP → unavailable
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
- PPO observado [player_1_log.json seq=193]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=195]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=196]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=577]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=205]: SELL → SELL
- PPO observado [player_1_log.json seq=207]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=208]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=217]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=609]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=217]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=219]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=220]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=641]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=665]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=230]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=231]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=240]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=672]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=240]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=241]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=242]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=700]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=251]: SELL → SELL
- PPO observado [player_1_log.json seq=252]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=253]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=728]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=735]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=262]: SELL → SELL
- PPO observado [player_1_log.json seq=263]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=265]: PASS → HOLD
- Outcome observado: placement=7 (correlação, não causalidade)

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
- PPO observado [player_2_log.json seq=113]: BUY → BUY_UNIT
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
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=135]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=136]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=137]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=418]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=442]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=146]: SELL → SELL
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
- PPO observado [player_2_log.json seq=159]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=160]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=482]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=506]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=169]: SELL → SELL
- PPO observado [player_2_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=171]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=522]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=538]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=180]: SELL → SELL
- PPO observado [player_2_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=182]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=546]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=191]: SELL → SELL
- PPO observado [player_2_log.json seq=192]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=193]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=578]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=202]: PASS → HOLD
- PPO observado [player_2_log.json seq=203]: PASS → HOLD
- PPO observado [player_2_log.json seq=204]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=213]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=610]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=213]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=214]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=215]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=224]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=642]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=666]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=224]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=225]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=226]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=673]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=235]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=236]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=237]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=701]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=246]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=729]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=736]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=257]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=259]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=268]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=755]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=761]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=767]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=268]: SELL → SELL
- PPO observado [player_2_log.json seq=269]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=773]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=278]: SELL → SELL
- PPO observado [player_2_log.json seq=279]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=280]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=797]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=815]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=289]: SELL → SELL
- PPO observado [player_2_log.json seq=290]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=291]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=300]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=819]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=823]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=300]: SELL → SELL
- PPO observado [player_2_log.json seq=301]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=302]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 29 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:1:29:113:native:Florescer:41,56,26,3,13,66,36,51@3
- Strategic Planner [shadow_planning seq=311]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=835]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=839]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=847]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=311]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=313]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:29:113:native:Florescer:41,56,26,3,13,66,36,51@3, native-candidate-set:v1:1:1:30:118:native:Enfeitiçador:41,11,28,20,3,55,30@4
- Strategic Planner [shadow_planning seq=322]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=851]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=859]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=859]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=863]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=322]: SELL → SELL
- PPO observado [player_2_log.json seq=323]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=324]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:30:118:native:Enfeitiçador:41,11,28,20,3,55,30@4
- Strategic Planner [shadow_planning seq=333]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=866]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=333]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=334]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=335]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=336]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 32 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:30:118:native:Enfeitiçador:41,11,28,20,3,55,30@4, native-candidate-set:v1:1:1:32:126:native:Florescer:41,56,26,36,3,51,66,13@5
- Strategic Planner [shadow_planning seq=345]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=881]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=884]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=890]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=884]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=887]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=890]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=345]: SELL → SELL
- PPO observado [player_2_log.json seq=346]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=347]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:32:126:native:Florescer:41,56,26,36,3,51,66,13@5, native-candidate-set:v1:1:1:33:131:native:Enfeitiçador:41,11,20,28,3,55,30@6
- Strategic Planner [shadow_planning seq=356]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=893]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=899]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=905]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=356]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=357]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=358]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=359]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:33:131:native:Enfeitiçador:41,11,20,28,3,55,30@6
- Strategic Planner [shadow_planning seq=368]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=908]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=920]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=368]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=369]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=370]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=371]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:33:131:native:Enfeitiçador:41,11,20,28,3,55,30@6
- Strategic Planner [shadow_planning seq=380]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=923]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=929]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=932]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=380]: SELL → SELL
- PPO observado [player_2_log.json seq=381]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=382]: SELL → SELL
- PPO observado [player_2_log.json seq=383]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:33:131:native:Enfeitiçador:41,11,20,28,3,55,30@6
- Strategic Planner [shadow_planning seq=392]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=938]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=950]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=392]: PASS → HOLD
- PPO observado [player_2_log.json seq=393]: PASS → HOLD
- PPO observado [player_2_log.json seq=394]: PASS → HOLD
- PPO observado [player_2_log.json seq=395]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 37 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:33:131:native:Enfeitiçador:41,11,20,28,3,55,30@6, native-candidate-set:v1:1:1:37:150:native:Florescer:41,26,56,3,66,36,51,13@7
- Strategic Planner [shadow_planning seq=404]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=953]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=956]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=959]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=962]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=404]: PASS → HOLD
- PPO observado [player_2_log.json seq=405]: PASS → HOLD
- PPO observado [player_2_log.json seq=406]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 38 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:37:150:native:Florescer:41,26,56,3,66,36,51,13@7, native-candidate-set:v1:1:1:38:155:native:Enfeitiçador:41,11,28,20,3,55,30@8
- Strategic Planner [shadow_planning seq=415]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=965]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=971]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=971]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=974]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=977]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=415]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=416]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=417]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=418]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 39 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:38:155:native:Enfeitiçador:41,11,28,20,3,55,30@8
- Strategic Planner [shadow_planning seq=427]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=980]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=986]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=989]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=992]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=427]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=428]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=429]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=430]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 40 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:38:155:native:Enfeitiçador:41,11,28,20,3,55,30@8, native-candidate-set:v1:1:1:40:164:native:Florescer:41,56,26,36,3,66,51,13@9
- Strategic Planner [shadow_planning seq=439]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=995]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=998]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=995]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=998]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1001]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=439]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=440]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=442]: PASS → HOLD
- Outcome observado: placement=3 (correlação, não causalidade)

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
- PPO observado [player_3_log.json seq=105]: PASS → HOLD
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
- PPO observado [player_3_log.json seq=172]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=539]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=182]: SELL → SELL
- PPO observado [player_3_log.json seq=184]: SELL → SELL
- PPO observado [player_3_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=547]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=555]: PIVOT (reason unavailable)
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
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=205]: SELL → SELL
- PPO observado [player_3_log.json seq=206]: SELL → SELL
- PPO observado [player_3_log.json seq=207]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=611]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=216]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=217]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=219]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:54:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=228]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=643]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=651]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=667]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=667]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=228]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=231]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=240]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=674]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=695]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=240]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=241]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=243]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=252]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=702]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=723]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=252]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=254]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=255]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=730]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=264]: SELL → SELL
- PPO observado [player_3_log.json seq=267]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=268]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=756]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=762]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=768]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=277]: SELL → SELL
- PPO observado [player_3_log.json seq=279]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=774]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=792]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=288]: SELL → SELL
- PPO observado [player_3_log.json seq=289]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=290]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:82:native:Florescer:51,56,26,41,36,3,66,13@3
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=798]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=299]: SELL → SELL
- PPO observado [player_3_log.json seq=301]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=303]: PASS → HOLD
- Outcome observado: placement=6 (correlação, não causalidade)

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
- PPO observado [player_4_log.json seq=105]: PASS → HOLD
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
- PPO observado [player_4_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=116]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=356]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=125]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=126]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=127]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=388]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=136]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=137]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=138]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=420]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=444]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=147]: SELL → SELL
- PPO observado [player_4_log.json seq=148]: BUY → BUY_UNIT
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
- PPO observado [player_4_log.json seq=159]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=160]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=484]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=169]: SELL → SELL
- PPO observado [player_4_log.json seq=170]: SELL → SELL
- PPO observado [player_4_log.json seq=172]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=181]: SELL → SELL
- PPO observado [player_4_log.json seq=182]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=548]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=192]: SELL → SELL
- PPO observado [player_4_log.json seq=193]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=580]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=604]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=204]: SELL → SELL
- PPO observado [player_4_log.json seq=206]: SELL → SELL
- PPO observado [player_4_log.json seq=207]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=612]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=636]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=216]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=217]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=218]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=644]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=668]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=668]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=227]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=231]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1, native-candidate-set:v1:1:3:22:88:native:Carrasco:26,27,61,45,53@2
- Strategic Planner [shadow_planning seq=240]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=675]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=696]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=240]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=242]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=244]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:22:88:native:Carrasco:26,27,61,45,53@2
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=703]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=253]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=254]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=255]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:22:88:native:Carrasco:26,27,61,45,53@2
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=731]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=264]: SELL → SELL
- PPO observado [player_4_log.json seq=265]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=266]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:22:88:native:Carrasco:26,27,61,45,53@2
- Strategic Planner [shadow_planning seq=275]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=757]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=769]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=763]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=275]: SELL → SELL
- PPO observado [player_4_log.json seq=276]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:22:88:native:Carrasco:26,27,61,45,53@2
- Strategic Planner [shadow_planning seq=285]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=775]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=285]: SELL → SELL
- PPO observado [player_4_log.json seq=287]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=288]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:22:88:native:Carrasco:26,27,61,45,53@2
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=799]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=799]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=297]: SELL → SELL
- PPO observado [player_4_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=300]: PASS → HOLD
- Outcome observado: placement=5 (correlação, não causalidade)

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
- PPO observado [player_5_log.json seq=104]: PASS → HOLD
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
- Strategic Planner [context_bridge seq=357]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=124]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=126]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=127]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=389]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=136]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=137]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=138]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=421]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=147]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=148]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=149]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=453]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=477]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=158]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=159]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=160]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=485]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=509]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=171]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=541]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=180]: SELL → SELL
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
- PPO observado [player_6_log.json seq=104]: PASS → HOLD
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
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=676]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=697]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=235]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=236]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=237]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=704]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=725]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=246]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=732]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=752]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=257]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=259]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=268]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=758]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=764]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=268]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=269]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=776]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=782]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=278]: SELL → SELL
- PPO observado [player_6_log.json seq=279]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=280]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=800]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=816]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=289]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=290]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=291]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=300]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=820]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=824]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=832]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=300]: SELL → SELL
- PPO observado [player_6_log.json seq=301]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=302]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=311]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=836]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=311]: SELL → SELL
- PPO observado [player_6_log.json seq=312]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=313]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=322]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=852]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=860]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=864]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=322]: SELL → SELL
- PPO observado [player_6_log.json seq=323]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=324]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 31 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=333]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=867]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=879]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=333]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=334]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=335]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=336]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=345]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=882]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=891]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=885]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=888]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=891]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=345]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=346]: SELL → SELL
- PPO observado [player_6_log.json seq=347]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=356]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=894]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=906]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=356]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=357]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=358]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=359]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=368]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=909]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=921]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=368]: SELL → SELL
- PPO observado [player_6_log.json seq=369]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=370]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=371]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=380]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=924]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=930]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=380]: SELL → SELL
- PPO observado [player_6_log.json seq=381]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=382]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=383]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=392]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=939]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=948]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=951]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=392]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=393]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=394]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=395]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=404]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=954]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=960]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=963]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=404]: SELL → SELL
- PPO observado [player_6_log.json seq=405]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=406]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=415]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=966]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=972]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=975]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=978]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=415]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=417]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=418]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=419]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=428]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=981]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=990]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=993]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=428]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=429]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=430]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=431]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=440]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=996]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=999]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1002]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1004]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=440]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=441]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=442]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=451]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1006]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1010]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1012]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1014]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=451]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=452]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=453]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=454]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 42 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 4 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:20:79:native:Florescer:36,56,26,41,3,66,51,13@2
- Strategic Planner [shadow_planning seq=463]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1016]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1018]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1020]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1022]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=463]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=465]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=466]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=468]: PASS → HOLD
- Outcome observado: placement=2 (correlação, não causalidade)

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
- PPO observado [player_7_log.json seq=161]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=162]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=487]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=171]: SELL → SELL
- PPO observado [player_7_log.json seq=172]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=182]: SELL → SELL
- PPO observado [player_7_log.json seq=183]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=184]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=551]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=193]: SELL → SELL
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
- PPO observado [player_7_log.json seq=204]: SELL → SELL
- PPO observado [player_7_log.json seq=205]: BUY → BUY_UNIT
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
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=647]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=670]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=226]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=227]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=229]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=677]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=698]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=698]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=238]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=240]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=241]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=250]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=705]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=726]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=726]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=250]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=251]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=252]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=261]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=733]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=261]: SELL → SELL
- PPO observado [player_7_log.json seq=262]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=263]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=272]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=759]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=765]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=273]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1, native-candidate-set:v1:1:6:26:101:native:Enfeitiçador:30,41,3,20,28,11,55@2
- Strategic Planner [shadow_planning seq=282]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=777]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=783]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=795]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=783]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=282]: SELL → SELL
- PPO observado [player_7_log.json seq=283]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=284]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:101:native:Enfeitiçador:30,41,3,20,28,11,55@2
- Strategic Planner [shadow_planning seq=293]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=801]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=817]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=817]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=293]: SELL → SELL
- PPO observado [player_7_log.json seq=294]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=295]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:101:native:Enfeitiçador:30,41,3,20,28,11,55@2
- Strategic Planner [shadow_planning seq=304]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=821]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=833]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=825]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=304]: SELL → SELL
- PPO observado [player_7_log.json seq=305]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=306]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:101:native:Enfeitiçador:30,41,3,20,28,11,55@2, native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=315]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=837]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=841]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=849]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=849]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=315]: SELL → SELL
- PPO observado [player_7_log.json seq=317]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=318]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=853]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=861]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=865]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=327]: SELL → SELL
- PPO observado [player_7_log.json seq=328]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=329]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=868]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=338]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=340]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=341]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=883]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=886]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=889]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=350]: SELL → SELL
- PPO observado [player_7_log.json seq=352]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=353]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=895]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=907]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=362]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=363]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=364]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=365]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=374]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=910]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=922]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=374]: PASS → HOLD
- PPO observado [player_7_log.json seq=375]: PASS → HOLD
- PPO observado [player_7_log.json seq=376]: PASS → HOLD
- PPO observado [player_7_log.json seq=377]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 35 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=386]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=925]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=937]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=931]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=934]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=386]: PASS → HOLD
- PPO observado [player_7_log.json seq=387]: PASS → HOLD
- PPO observado [player_7_log.json seq=388]: PASS → HOLD
- PPO observado [player_7_log.json seq=389]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 36 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=398]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=940]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=952]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=949]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=952]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=398]: PASS → HOLD
- PPO observado [player_7_log.json seq=399]: PASS → HOLD
- PPO observado [player_7_log.json seq=400]: PASS → HOLD
- PPO observado [player_7_log.json seq=401]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 37 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3
- Strategic Planner [shadow_planning seq=410]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=955]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=964]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=958]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=961]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=964]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=410]: PASS → HOLD
- PPO observado [player_7_log.json seq=411]: PASS → HOLD
- PPO observado [player_7_log.json seq=412]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 38 (same_player_round)
- Strategic reviews únicos: 4 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:29:113:native:Florescer:56,26,36,41,3,13,66,51@3, native-candidate-set:v1:1:6:38:154:native:Enfeitiçador:30,41,3,28,20,11,55@4
- Strategic Planner [shadow_planning seq=421]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=967]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=970]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=979]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=973]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=976]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=979]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=421]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=422]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=423]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=424]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 39 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:154:native:Enfeitiçador:30,41,3,28,20,11,55@4
- Strategic Planner [shadow_planning seq=433]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=982]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=994]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=988]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=991]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=994]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=433]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=434]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=435]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=436]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 40 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:154:native:Enfeitiçador:30,41,3,28,20,11,55@4
- Strategic Planner [shadow_planning seq=445]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=997]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1000]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1005]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1003]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1005]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=445]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=446]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=447]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 41 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:154:native:Enfeitiçador:30,41,3,28,20,11,55@4
- Strategic Planner [shadow_planning seq=456]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1007]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1015]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1011]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1013]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1015]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=456]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=457]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=458]: PASS → HOLD
- PPO observado [player_7_log.json seq=459]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 42 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:154:native:Enfeitiçador:30,41,3,28,20,11,55@4
- Strategic Planner [shadow_planning seq=468]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1017]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1021]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1023]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1024]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=468]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=469]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=470]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=471]: PASS → HOLD
- Outcome observado: placement=1 (correlação, não causalidade)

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
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=HOLD · contextual=MOVE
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
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=125]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=127]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=128]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=137]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=392]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=137]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=138]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=139]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=424]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=448]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=148]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=149]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=150]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=456]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=159]: SELL → SELL
- PPO observado [player_8_log.json seq=161]: SELL → SELL
- PPO observado [player_8_log.json seq=162]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=488]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=512]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=171]: SELL → SELL
- PPO observado [player_8_log.json seq=172]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=182]: SELL → SELL
- PPO observado [player_8_log.json seq=184]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=552]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=576]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=194]: SELL → SELL
- PPO observado [player_8_log.json seq=195]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=196]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:5:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=584]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=608]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=205]: SELL → SELL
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
- PPO observado [player_8_log.json seq=218]: BUY → BUY_UNIT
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
- Evaluators [composition_diagnostics.jsonl seq=671]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=228]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=229]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=232]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=241]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=678]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=699]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=241]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=243]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=245]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=254]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=706]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=727]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=254]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=255]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=256]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=265]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=734]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=265]: SELL → SELL
- PPO observado [player_8_log.json seq=267]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=269]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=760]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=766]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=278]: SELL → SELL
- PPO observado [player_8_log.json seq=279]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:83:native:Caçador:52,39,56,16,9@3, native-candidate-set:v1:1:7:26:101:native:Primordial:52,40,69,49@4
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=778]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=784]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=796]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=784]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=288]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=290]: SELL → SELL
- PPO observado [player_8_log.json seq=293]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:26:101:native:Primordial:52,40,69,49@4, native-candidate-set:v1:1:7:27:106:native:Caçador:52,16,56,39,9@5
- Strategic Planner [shadow_planning seq=302]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=802]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=814]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=818]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=302]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=304]: SELL → SELL
- PPO observado [player_8_log.json seq=305]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:106:native:Caçador:52,16,56,39,9@5
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=822]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=830]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=314]: SELL → SELL
- PPO observado [player_8_log.json seq=316]: SELL → SELL
- PPO observado [player_8_log.json seq=317]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:106:native:Caçador:52,16,56,39,9@5
- Strategic Planner [shadow_planning seq=326]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=838]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=850]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=850]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=326]: SELL → SELL
- PPO observado [player_8_log.json seq=328]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=329]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:27:106:native:Caçador:52,16,56,39,9@5
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=854]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=862]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=338]: SELL → SELL
- PPO observado [player_8_log.json seq=340]: SELL → SELL
- PPO observado [player_8_log.json seq=343]: PASS → HOLD
- Outcome observado: placement=4 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
