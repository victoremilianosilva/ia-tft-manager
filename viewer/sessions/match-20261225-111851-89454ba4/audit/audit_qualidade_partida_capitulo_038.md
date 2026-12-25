<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: 89454ba4-db2e-4d0a-a61d-b5c5794c2606
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 44 / 7
- Último step concluído: 249
- Jogadores ainda vivos: 7

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 260

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1596 | sim |
| Economic Controller | 1202 | sim |
| Economy evidence records | 1596 | sim |
| Economy evidence valid | 1575 | sim |
| Board evidence records | 1596 | sim |
| Board evidence valid | 1575 | sim |
| Item evidence records | 1596 | sim |
| Item evidence valid | 1575 | sim |
| Unit Priority | 1596 | sim |
| Lineup Planner | 1596 | sim |
| Composition Intelligence | 1596 | sim |
| Action Evaluator baseline | 1202 | sim |
| Contextual Action Evaluator | 1202 | sim |
| Ações PPO observadas | 1343 | sim |
| Outcomes | 260 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 1575
- Divergências baseline × contextual nesses snapshots: 427
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 1210.
- Pares contexto/ação com identidade exata: 1210.
- Pares exatos com Evaluator disponível: 1202.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 1131 | 448 | 683 | 79 |
| Contextual | 1144 | 481 | 663 | 66 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 1343 |
| Contextual | 0 | 0 | 0 | 1343 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 11 | 437 | 683 | 79 |
| Contextual | 10 | 471 | 663 | 66 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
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
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |

## Timeline correlacionada

### Jogador 1 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=9]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=17]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=25]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=49]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=57]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=65]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=97]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=105]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=27]: PASS → HOLD
- PPO observado [player_1_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=113]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=145]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=153]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=42]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=161]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=185]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=193]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=51]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=54]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=63]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=201]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=225]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=63]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=65]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=67]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=249]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=289]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=76]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=77]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=79]: PASS → HOLD
- PPO observado [player_1_log.json seq=80]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=297]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=321]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=329]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=89]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=91]: PASS → HOLD
- PPO observado [player_1_log.json seq=92]: PASS → HOLD
- PPO observado [player_1_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=345]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=385]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=102]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=105]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=106]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=115]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=393]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=417]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=116]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=117]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=118]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=119]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=128]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=441]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=481]: baseline=HOLD · contextual=MOVE
- PPO observado [player_1_log.json seq=128]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=130]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=131]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=132]: PASS → HOLD
- PPO observado [player_1_log.json seq=133]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=142]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=489]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=513]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=HOLD · contextual=MOVE
- PPO observado [player_1_log.json seq=142]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=145]: PASS → HOLD
- PPO observado [player_1_log.json seq=146]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=155]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=537]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=561]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=155]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=158]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=167]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=577]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=609]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=167]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=171]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=625]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=180]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=665]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=697]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=192]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=195]: PASS → HOLD
- PPO observado [player_1_log.json seq=196]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=713]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=207]: PASS → HOLD
- PPO observado [player_1_log.json seq=208]: PASS → HOLD
- PPO observado [player_1_log.json seq=209]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=761]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=801]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=218]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=221]: PASS → HOLD
- PPO observado [player_1_log.json seq=222]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=231]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=809]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=849]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=231]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=232]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=233]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=234]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=235]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=857]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=889]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=244]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=245]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:21:117:native:Emanador:2,33,44,48,24@2, native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=905]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=929]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=929]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=257]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=259]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=260]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=261]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=262]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:21:117:native:Emanador:2,33,44,48,24@2, native-candidate-set:v1:1:0:22:122:native:Fera do Rift:2,9,35,18,57,34,15,21@3
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=953]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=969]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=977]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=985]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=993]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=271]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=273]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=274]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:22:122:native:Fera do Rift:2,9,35,18,57,34,15,21@3, native-candidate-set:v1:1:0:23:127:native:Emanador:2,33,44,48,24@4
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1001]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1009]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1017]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1025]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1033]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_1_log.json seq=284]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=286]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=287]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=288]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:23:127:native:Emanador:2,33,44,48,24@4, native-candidate-set:v1:1:0:24:132:native:Fera do Rift:2,9,18,35,21,57,34,15@5
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1041]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1048]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1062]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1069]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1076]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=297]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=299]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=300]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=301]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:24:132:native:Fera do Rift:2,9,18,35,21,57,34,15@5
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1083]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1107]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1113]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1119]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_1_log.json seq=311]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=314]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=315]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:24:132:native:Fera do Rift:2,9,18,35,21,57,34,15@5, native-candidate-set:v1:1:0:26:146:native:Emanador:2,33,44,48,24@6
- Strategic Planner [shadow_planning seq=324]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1125]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1137]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1143]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1149]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1155]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=324]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=325]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=326]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=327]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=328]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:26:146:native:Emanador:2,33,44,48,24@6, native-candidate-set:v1:1:0:27:151:native:Fera do Rift:2,9,18,35,57,34,15,21@7
- Strategic Planner [shadow_planning seq=337]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1161]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1166]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1181]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1186]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1191]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=338]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=340]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=341]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=342]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:27:151:native:Fera do Rift:2,9,18,35,57,34,15,21@7
- Strategic Planner [shadow_planning seq=351]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1196]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1216]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1221]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1226]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=352]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=353]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=354]: PASS → HOLD
- PPO observado [player_1_log.json seq=355]: PASS → HOLD
- PPO observado [player_1_log.json seq=356]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:27:151:native:Fera do Rift:2,9,18,35,57,34,15,21@7, native-candidate-set:v1:1:0:29:166:native:Emanador:2,33,44,48,24@8
- Strategic Planner [shadow_planning seq=365]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1231]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1241]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1251]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1256]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1261]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=366]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=367]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=368]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=369]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=370]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:30:171:native:Fera do Rift:2,9,18,35,57,15,21,34@9, native-candidate-set:v1:1:0:30:176:native:Emanador:2,33,44,48,24@10
- Strategic Planner [shadow_planning seq=379]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1266]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1291]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1286]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1291]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1296]: baseline=HOLD · contextual=HOLD
- PPO observado [player_1_log.json seq=380]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=381]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=382]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=383]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=384]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 31 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:0:30:176:native:Emanador:2,33,44,48,24@10, native-candidate-set:v1:1:0:31:181:native:Fera do Rift:2,9,35,18,21,57,15,34@11
- Strategic Planner [shadow_planning seq=393]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1301]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1316]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1321]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1326]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1331]: baseline=MOVE · contextual=MOVE
- PPO observado [player_1_log.json seq=394]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=395]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=396]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=397]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=399]: PASS → HOLD
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 2 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=2]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=10]: baseline=NONE · contextual=HOLD
- PPO observado [player_2_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=18]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=50]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=58]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=66]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=98]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=106]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=27]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=114]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=146]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=154]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=40]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=42]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=162]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=186]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=194]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=51]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=52]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=53]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=55]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=202]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=226]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=64]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=68]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=70]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=71]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=72]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1, native-candidate-set:v1:1:1:7:34:native:Espinhos Negros:11,27,8,64,25,47@2
- Strategic Planner [shadow_planning seq=82]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=250]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=266]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=290]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=82]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=84]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=85]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=86]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=87]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:7:34:native:Espinhos Negros:11,27,8,64,25,47@2, native-candidate-set:v1:1:1:8:40:native:Enfeitiçador:11,20,28,41,3,55,30@3
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=298]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=314]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=322]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=330]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=97]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=98]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=99]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=100]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=101]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:8:40:native:Enfeitiçador:11,20,28,41,3,55,30@3, native-candidate-set:v1:1:1:9:45:native:Espinhos Negros:11,27,64,25,47,8@4
- Strategic Planner [shadow_planning seq=111]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=346]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=354]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=386]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=111]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=113]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=114]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=116]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=117]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:10:50:native:Enfeitiçador:11,20,3,28,41,55,30@5, native-candidate-set:v1:1:1:10:55:native:Espinhos Negros:11,27,64,25,47,8@6
- Strategic Planner [shadow_planning seq=126]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=394]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=434]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=418]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=126]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=127]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=128]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=130]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=131]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:10:55:native:Espinhos Negros:11,27,64,25,47,8@6, native-candidate-set:v1:1:1:11:60:native:Enfeitiçador:11,3,20,28,41,55,30@7
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=442]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=474]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=474]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=482]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=140]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=141]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=145]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:11:60:native:Enfeitiçador:11,3,20,28,41,55,30@7, native-candidate-set:v1:1:1:12:65:native:Vivaz:11,39,24,59,37,4@8
- Strategic Planner [shadow_planning seq=154]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=490]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=514]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=514]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=154]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=155]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=158]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:12:65:native:Vivaz:11,39,24,59,37,4@8, native-candidate-set:v1:1:1:13:70:native:Enfeitiçador:11,20,3,28,41,55,30@9
- Strategic Planner [shadow_planning seq=167]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=538]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=554]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=167]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=170]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:13:70:native:Enfeitiçador:11,20,3,28,41,55,30@9, native-candidate-set:v1:1:1:14:75:native:Espinhos Negros:11,27,25,64,47,8@10
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=578]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=594]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=610]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=179]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=180]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:14:75:native:Espinhos Negros:11,27,25,64,47,8@10, native-candidate-set:v1:1:1:15:80:native:Enfeitiçador:11,20,3,28,41,55,30@11
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=626]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=634]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=192]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:15:80:native:Enfeitiçador:11,20,3,28,41,55,30@11, native-candidate-set:v1:1:1:16:85:native:Espinhos Negros:11,27,64,25,47,8@12
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=666]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=674]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=698]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=204]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=208]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=209]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:90:native:Enfeitiçador:11,20,3,28,41,55,30@13, native-candidate-set:v1:1:1:17:95:native:Espinhos Negros:11,27,64,25,47,8@14
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=714]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=754]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=221]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=222]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=223]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:95:native:Espinhos Negros:11,27,64,25,47,8@14, native-candidate-set:v1:1:1:18:100:native:Enfeitiçador:11,20,3,28,41,55,30@15
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=762]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=794]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=802]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=233]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=234]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=236]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=237]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:18:100:native:Enfeitiçador:11,20,3,28,41,55,30@15, native-candidate-set:v1:1:1:19:105:native:Vivaz:11,39,4,24,59,37@16
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=810]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=834]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=850]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=246]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=247]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=249]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=250]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=251]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:19:105:native:Vivaz:11,39,4,24,59,37@16, native-candidate-set:v1:1:1:20:110:native:Enfeitiçador:11,3,20,28,41,55,30@17
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=858]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=874]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=890]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=262]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=263]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=264]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=266]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:20:110:native:Enfeitiçador:11,3,20,28,41,55,30@17, native-candidate-set:v1:1:1:21:115:native:Vivaz:11,39,59,37,4,24@18
- Strategic Planner [shadow_planning seq=275]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=906]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=914]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=930]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=275]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=276]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=277]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=278]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=279]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:22:120:native:Enfeitiçador:11,3,20,28,41,55,30@19, native-candidate-set:v1:1:1:22:125:native:Vivaz:11,39,24,59,37,4@20
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=954]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=994]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=978]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=994]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=288]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=289]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=291]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=292]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=293]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:22:125:native:Vivaz:11,39,24,59,37,4@20, native-candidate-set:v1:1:1:23:130:native:Enfeitiçador:11,3,20,28,41,55,30@21
- Strategic Planner [shadow_planning seq=302]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1002]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1034]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1018]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1026]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1034]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=302]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=304]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=305]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=306]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:23:130:native:Enfeitiçador:11,3,20,28,41,55,30@21, native-candidate-set:v1:1:1:24:135:native:Espinhos Negros:11,27,64,25,47,8@22
- Strategic Planner [shadow_planning seq=315]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1042]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1070]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1063]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1070]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1077]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=315]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=316]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=318]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=319]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=321]: PASS → HOLD
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 3 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=3]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=11]: baseline=NONE · contextual=HOLD
- PPO observado [player_3_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 4 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=19]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=27]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=51]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=51]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=59]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=67]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=99]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=107]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=27]: PASS → HOLD
- PPO observado [player_3_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=115]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=147]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=155]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=42]: PASS → HOLD
- PPO observado [player_3_log.json seq=43]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=52]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=163]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=187]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=195]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=54]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=55]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=203]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=227]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=64]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=67]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=68]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=69]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=251]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=291]: baseline=HOLD · contextual=MOVE
- PPO observado [player_3_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=81]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=299]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=323]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=331]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=HOLD · contextual=MOVE
- PPO observado [player_3_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=93]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=94]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=95]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=104]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=347]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=387]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=105]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=106]: PASS → HOLD
- PPO observado [player_3_log.json seq=107]: PASS → HOLD
- PPO observado [player_3_log.json seq=108]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=395]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=419]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=117]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=118]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=119]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=120]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=121]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=130]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=443]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=475]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=483]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=130]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=131]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=132]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=133]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=134]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=491]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=515]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=145]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=146]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=147]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=156]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=539]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=563]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=158]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=159]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=579]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=611]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=168]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=171]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=172]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=627]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=643]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=183]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=184]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=667]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=699]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=195]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=196]: PASS → HOLD
- PPO observado [player_3_log.json seq=197]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=715]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=208]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=209]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=210]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=763]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=BUY_UNIT · contextual=MOVE
- PPO observado [player_3_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=221]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=222]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=223]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=811]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=835]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=851]: baseline=BUY_UNIT · contextual=MOVE
- PPO observado [player_3_log.json seq=232]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=233]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=234]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=236]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=245]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=859]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=883]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=891]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=245]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=248]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=249]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:116:native:Florescer:56,26,41,36,3,51,66,13@2, native-candidate-set:v1:1:2:2:4:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=258]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=907]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=923]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=931]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=259]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=260]: PASS → HOLD
- PPO observado [player_3_log.json seq=261]: PASS → HOLD
- PPO observado [player_3_log.json seq=262]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:116:native:Florescer:56,26,41,36,3,51,66,13@2
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=955]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=979]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=995]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=271]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=273]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=274]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:116:native:Florescer:56,26,41,36,3,51,66,13@2
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1003]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1019]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1027]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1035]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=284]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=286]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=287]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:116:native:Florescer:56,26,41,36,3,51,66,13@2
- Strategic Planner [shadow_planning seq=296]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1043]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1064]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1071]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1078]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=296]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=297]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=299]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=300]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:116:native:Florescer:56,26,41,36,3,51,66,13@2
- Strategic Planner [shadow_planning seq=309]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1084]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1108]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1114]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1120]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=310]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=311]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=314]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:116:native:Florescer:56,26,41,36,3,51,66,13@2
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1126]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1144]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1150]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1156]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=323]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=324]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=325]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=326]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=328]: PASS → HOLD
- Outcome observado: placement=6 (correlação, não causalidade)

### Jogador 4 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=4]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=12]: baseline=NONE · contextual=HOLD
- PPO observado [player_4_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=20]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=52]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=60]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=68]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=100]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=108]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=27]: PASS → HOLD
- PPO observado [player_4_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=116]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=148]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=156]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=42]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=43]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=52]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=164]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=188]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=196]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=54]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=55]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=204]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=228]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=64]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=65]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=67]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=68]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=252]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=292]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=77]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=81]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=300]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=324]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=332]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=90]: SELL → SELL
- PPO observado [player_4_log.json seq=91]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=92]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=93]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=94]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=348]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=388]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=105]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=106]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=107]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=116]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=396]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=420]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=116]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=117]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=118]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=120]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=121]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2, native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=130]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=444]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=460]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=476]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=484]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=130]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=131]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=132]: PASS → HOLD
- PPO observado [player_4_log.json seq=133]: PASS → HOLD
- PPO observado [player_4_log.json seq=134]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=492]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=516]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=145]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=146]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=147]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=156]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=540]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=158]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=159]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=580]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=612]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=171]: PASS → HOLD
- PPO observado [player_4_log.json seq=172]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=628]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=644]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=183]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=184]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=668]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=700]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=194]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=195]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=196]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=197]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=716]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=208]: PASS → HOLD
- PPO observado [player_4_log.json seq=209]: PASS → HOLD
- PPO observado [player_4_log.json seq=210]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=764]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=221]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=222]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=223]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=812]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=232]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=233]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=234]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=236]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=245]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=860]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=884]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=245]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=248]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=249]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=258]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=908]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=932]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=948]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=258]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=261]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=262]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=263]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=272]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=956]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=980]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=988]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=996]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=273]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=274]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=275]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=276]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=285]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1004]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1020]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1028]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1036]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=286]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=287]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=288]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1044]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1065]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1072]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1079]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=297]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=299]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=300]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=301]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1085]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1109]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1115]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1121]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=311]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=314]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=315]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=324]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1127]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1145]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1151]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1157]: baseline=HOLD · contextual=HOLD
- PPO observado [player_4_log.json seq=324]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=325]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=326]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=327]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=328]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=337]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1162]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1182]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1187]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1192]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=338]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=339]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=340]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=341]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=342]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=351]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1197]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1217]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1222]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1227]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=352]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=353]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=354]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=355]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=356]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2
- Strategic Planner [shadow_planning seq=365]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1232]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1252]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1257]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1262]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=366]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=367]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=368]: PASS → HOLD
- PPO observado [player_4_log.json seq=369]: PASS → HOLD
- PPO observado [player_4_log.json seq=370]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:11:58:native:Florescer:13,56,26,41,36,3,66,51@2, native-candidate-set:v1:1:3:30:173:native:Caçador:52,56,39,16,9@3
- Strategic Planner [shadow_planning seq=379]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1267]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1277]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1287]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1292]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1297]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=380]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=381]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=382]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=383]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=384]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:173:native:Caçador:52,56,39,16,9@3
- Strategic Planner [shadow_planning seq=393]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1302]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1322]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1327]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1332]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=394]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=395]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=396]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=397]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=398]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:173:native:Caçador:52,56,39,16,9@3
- Strategic Planner [shadow_planning seq=407]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1336]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1352]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1356]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1360]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=408]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=409]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=410]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=411]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=412]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:173:native:Caçador:52,56,39,16,9@3
- Strategic Planner [shadow_planning seq=421]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1364]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1380]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1384]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1388]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=422]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=423]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=424]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=425]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=426]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:173:native:Caçador:52,56,39,16,9@3
- Strategic Planner [shadow_planning seq=435]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1392]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1407]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1410]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1413]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=437]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=438]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=439]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=440]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=441]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:173:native:Caçador:52,56,39,16,9@3
- Strategic Planner [shadow_planning seq=450]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1416]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1431]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1434]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1437]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_4_log.json seq=452]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=453]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=454]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=455]: PASS → HOLD
- PPO observado [player_4_log.json seq=457]: PASS → HOLD
- Outcome observado: placement=3 (correlação, não causalidade)

### Jogador 5 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=5]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=13]: baseline=NONE · contextual=HOLD
- PPO observado [player_5_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=21]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=29]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=53]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=61]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=69]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=101]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=109]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=27]: PASS → HOLD
- PPO observado [player_5_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=117]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=149]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=157]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=41]: PASS → HOLD
- PPO observado [player_5_log.json seq=42]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=165]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=189]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=197]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=51]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=54]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=63]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=205]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=229]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=63]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=65]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=67]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=253]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=293]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=76]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=77]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=80]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=301]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=325]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=333]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=89]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=349]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=389]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=102]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=105]: PASS → HOLD
- PPO observado [player_5_log.json seq=106]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=115]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=397]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=421]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=116]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=117]: PASS → HOLD
- PPO observado [player_5_log.json seq=118]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=119]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=128]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=445]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=485]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=128]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=129]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=130]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=131]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=132]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=141]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=493]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=517]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=141]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=142]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=145]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=154]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=541]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=565]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=154]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=155]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=157]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=166]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=581]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=613]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=621]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=166]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=167]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=170]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=629]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=661]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=179]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=180]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=182]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=669]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=701]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=191]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=192]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2, native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=717]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=733]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=204]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=208]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=217]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=765]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=797]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=217]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=218]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=221]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=230]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=813]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=230]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=231]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=232]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=233]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=234]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=243]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=861]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=885]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=893]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=243]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=244]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=245]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=247]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=256]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=909]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=949]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=256]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=259]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=261]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=270]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=957]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=981]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=989]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=997]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=270]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=271]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=273]: PASS → HOLD
- PPO observado [player_5_log.json seq=274]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=283]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1005]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1021]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1029]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1037]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=283]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=284]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=286]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=295]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1045]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1066]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1073]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1080]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=295]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=296]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=297]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=299]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=308]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1086]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1110]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1116]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1122]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=309]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=310]: PASS → HOLD
- PPO observado [player_5_log.json seq=311]: PASS → HOLD
- PPO observado [player_5_log.json seq=312]: PASS → HOLD
- PPO observado [player_5_log.json seq=313]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=322]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1128]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1146]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1152]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1158]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=322]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=323]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=324]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=325]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=326]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=335]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1163]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1183]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1188]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1193]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=336]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=337]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=338]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=340]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=349]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1198]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1218]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1223]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1228]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=350]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=351]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=352]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=353]: PASS → HOLD
- PPO observado [player_5_log.json seq=354]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=363]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1233]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1253]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1258]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1263]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=364]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=365]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=366]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=367]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=368]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=377]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1268]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1288]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1293]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1298]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=378]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=379]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=380]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=381]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=382]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=391]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1303]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1323]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1328]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1333]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=392]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=393]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=394]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=395]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=396]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=405]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1337]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1353]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1357]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1361]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=406]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=407]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=408]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=409]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=410]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:17:92:native:Florescer:13,56,26,41,3,66,36,51@2
- Strategic Planner [shadow_planning seq=419]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1365]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1381]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1385]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1389]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=420]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=421]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=422]: PASS → HOLD
- PPO observado [player_5_log.json seq=423]: PASS → HOLD
- PPO observado [player_5_log.json seq=425]: PASS → HOLD
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 6 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=6]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=14]: baseline=NONE · contextual=HOLD
- PPO observado [player_6_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 4 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=22]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=30]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=46]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=54]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=62]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=14]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=15]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=70]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=102]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=110]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=25]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=27]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=29]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=30]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=39]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=118]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=126]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=150]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=158]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=42]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=43]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=52]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=166]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=174]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=190]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=198]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=54]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=55]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=206]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=230]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=65]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=66]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=68]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=254]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=294]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=77]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=81]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=302]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=326]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=334]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=90]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=93]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=94]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=95]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=104]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=350]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=390]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=105]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=106]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=107]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=108]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=398]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=422]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=117]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=118]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=119]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=120]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=121]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=130]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=446]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=478]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=486]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=130]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=131]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=132]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=133]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=134]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=494]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=518]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=145]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=146]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=147]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=156]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=542]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=566]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=156]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=158]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=159]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=582]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=614]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=171]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=172]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=630]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=646]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=662]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=183]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=184]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=670]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=702]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=195]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=196]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=197]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=206]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=718]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=208]: PASS → HOLD
- PPO observado [player_6_log.json seq=209]: PASS → HOLD
- PPO observado [player_6_log.json seq=210]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=766]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=221]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=222]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=223]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=814]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=232]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=233]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=234]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=235]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=236]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=245]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=862]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=886]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=894]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=245]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=248]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=249]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=258]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=910]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=934]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=950]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=259]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=261]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=262]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=958]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=982]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=990]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=998]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=271]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=273]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=274]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1006]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1022]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1030]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1038]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=284]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=286]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=287]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=296]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1046]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1067]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1074]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1081]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=296]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=297]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=299]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=300]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=309]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1087]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1111]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1117]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1123]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=310]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=311]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=314]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1129]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1147]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1153]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1159]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=323]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=324]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=325]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=326]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=327]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=336]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1164]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1184]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1189]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1194]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=337]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=338]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=340]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=341]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1199]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1219]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1224]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1229]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=351]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=352]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=353]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=354]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=355]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=364]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1234]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1254]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1259]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1264]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=365]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=366]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=367]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=368]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=369]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=378]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1269]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1289]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1294]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1299]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=379]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=380]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=381]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=382]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=383]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1
- Strategic Planner [shadow_planning seq=392]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1304]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1324]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1329]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1334]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=393]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=394]: PASS → HOLD
- PPO observado [player_6_log.json seq=395]: PASS → HOLD
- PPO observado [player_6_log.json seq=396]: PASS → HOLD
- PPO observado [player_6_log.json seq=397]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1, native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=406]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1338]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1346]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1354]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1358]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1362]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=407]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=408]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=409]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=410]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=411]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=420]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1366]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1382]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1386]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1390]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=421]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=422]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=423]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=424]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=425]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=434]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1393]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1408]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1411]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1414]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=436]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=437]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=438]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=439]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=440]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=449]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1417]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1432]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1435]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1438]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=452]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=453]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=454]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=455]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=456]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=465]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1440]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1452]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1454]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1456]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=468]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=469]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=470]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=471]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=472]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=481]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1458]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1470]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1472]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1474]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=484]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=485]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=486]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=487]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=488]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=497]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1476]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1488]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1490]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1492]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=500]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=501]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=502]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=503]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=504]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=513]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1494]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1506]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1508]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1510]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=516]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=517]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=518]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=519]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=520]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=529]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1512]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1524]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1526]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1528]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=532]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=533]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=534]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=535]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=536]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=545]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1530]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1542]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1544]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1546]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=548]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=549]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=550]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=551]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=552]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 42 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=561]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1548]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1558]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1560]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1562]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=563]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=564]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=565]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=566]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=567]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 43 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=576]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1564]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1574]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1576]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1578]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=578]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=579]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=580]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=581]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=582]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 44 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:32:187:native:Florescer:56,26,41,36,3,13,66,51@2
- Strategic Planner [shadow_planning seq=591]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1580]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1590]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1592]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1594]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=593]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=594]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=595]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=596]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=598]: PASS → HOLD
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 7 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=7]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=15]: baseline=NONE · contextual=HOLD
- PPO observado [player_7_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=23]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=55]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=63]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=71]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=103]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=111]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=27]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=119]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=151]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=159]: baseline=HOLD · contextual=MOVE
- PPO observado [player_7_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=41]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=42]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=43]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=52]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=167]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=191]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=199]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=54]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=55]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=64]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=207]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=231]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=65]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=67]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=68]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=255]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=295]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=77]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=80]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=81]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=303]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=327]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=335]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=92]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=93]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=94]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=351]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=391]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=105]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=106]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=107]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=116]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=399]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=423]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=116]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=117]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=118]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=119]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=120]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=447]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=479]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=487]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=129]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=130]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=131]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=132]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=133]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=142]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=495]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=519]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=142]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=145]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=146]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=155]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=543]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=155]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=158]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=167]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=583]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=615]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=167]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=171]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=631]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=180]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=181]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=182]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=671]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=703]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=192]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=195]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=196]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=719]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=205]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=208]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=209]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=767]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=799]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=218]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=221]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=222]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=231]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=815]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=231]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=232]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=233]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=234]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=235]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=863]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=887]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=895]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=244]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=245]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=911]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=951]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=257]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=259]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=261]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=262]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=959]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=983]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=991]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=999]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=271]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=272]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=273]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=274]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1007]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1023]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1031]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1039]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=284]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=286]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=287]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=296]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1047]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1068]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1075]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1082]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=296]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=297]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=298]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=299]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=300]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=309]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1088]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1112]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1118]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1124]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=310]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=311]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=312]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=314]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:146:native:Enfeitiçador:41,3,20,28,11,55,30@2, native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1130]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1142]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1148]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1154]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1160]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=323]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=324]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=325]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=326]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=327]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:146:native:Enfeitiçador:41,3,20,28,11,55,30@2, native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=336]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1165]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=1170]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1185]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1190]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1195]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=337]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=338]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=339]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=340]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=341]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1200]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1220]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1225]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1230]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=351]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=352]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=353]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=354]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=355]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=364]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1235]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1255]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1260]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1265]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=365]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=366]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=367]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=368]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=369]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=378]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1270]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1290]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1295]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1300]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=379]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=380]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=381]: PASS → HOLD
- PPO observado [player_7_log.json seq=382]: PASS → HOLD
- PPO observado [player_7_log.json seq=383]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=392]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1305]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1325]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1330]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1335]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=393]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=394]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=395]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=396]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=397]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=406]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1339]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1355]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1359]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1363]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=407]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=408]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=409]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=410]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=411]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=13) · PPO actions: 6 · Composition snapshots: 7 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=420]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1367]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1383]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1387]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1391]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=421]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=422]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=423]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=424]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=425]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=434]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1394]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1409]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1412]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1415]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=436]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=437]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=438]: PASS → HOLD
- PPO observado [player_7_log.json seq=439]: PASS → HOLD
- PPO observado [player_7_log.json seq=440]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=449]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1418]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1433]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1436]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1439]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=451]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=452]: PASS → HOLD
- PPO observado [player_7_log.json seq=453]: PASS → HOLD
- PPO observado [player_7_log.json seq=454]: PASS → HOLD
- PPO observado [player_7_log.json seq=455]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=464]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1441]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1453]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1455]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1457]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=467]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=468]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=469]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=470]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=471]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3
- Strategic Planner [shadow_planning seq=480]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1459]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1471]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1473]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1475]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=483]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=484]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=485]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=486]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=487]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 38 (same_player_round)
- Strategic reviews únicos: 3 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:27:151:native:Florescer:56,26,41,36,3,66,51,13@3, native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=496]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1477]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=1481]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1489]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1491]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1493]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=499]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=500]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=501]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=502]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=503]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=512]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1495]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1507]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1509]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1511]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=515]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=516]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=517]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=518]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=519]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=528]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1513]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1527]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1529]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=531]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=532]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=533]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=534]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=535]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=17) · PPO actions: 8 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=544]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1531]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1543]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1545]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1547]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=547]: PASS → HOLD
- PPO observado [player_7_log.json seq=548]: PASS → HOLD
- PPO observado [player_7_log.json seq=549]: PASS → HOLD
- PPO observado [player_7_log.json seq=550]: PASS → HOLD
- PPO observado [player_7_log.json seq=551]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 42 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=560]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1549]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1561]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1563]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=562]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=563]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=564]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=565]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=566]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 43 (same_player_round)
- Strategic reviews únicos: 2 (observações=15) · PPO actions: 7 · Composition snapshots: 8 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=575]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1565]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1575]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1577]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1579]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=577]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=578]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=579]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=580]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=581]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 44 (same_player_round)
- Strategic reviews únicos: 2 (observações=16) · PPO actions: 7 · Composition snapshots: 9 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:38:235:native:Enfeitiçador:41,3,28,20,11,55,30@4
- Strategic Planner [shadow_planning seq=590]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1581]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1593]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1595]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1596]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_7_log.json seq=592]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=593]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=594]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=595]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=596]: PASS → HOLD
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 8 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=8]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=16]: baseline=NONE · contextual=HOLD
- PPO observado [player_8_log.json seq=2]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=3]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=24]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=32]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=56]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=64]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=14]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=15]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=16]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=25]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=72]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=104]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=112]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=25]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=26]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=27]: PASS → HOLD
- PPO observado [player_8_log.json seq=28]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=29]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=38]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=120]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=152]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=160]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=38]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=39]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=40]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=41]: PASS → HOLD
- PPO observado [player_8_log.json seq=42]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=51]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=168]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=192]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=200]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=51]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=52]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=53]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=54]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=63]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=208]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=232]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=232]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=63]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=64]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=65]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=67]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=256]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=296]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=76]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=77]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=79]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=80]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=304]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=328]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=336]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=89]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=91]: PASS → HOLD
- PPO observado [player_8_log.json seq=92]: PASS → HOLD
- PPO observado [player_8_log.json seq=93]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=352]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=392]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=102]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=104]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=105]: PASS → HOLD
- PPO observado [player_8_log.json seq=106]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=115]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=400]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=424]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=116]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=117]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=118]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=119]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=128]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=448]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=488]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=128]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=129]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=130]: PASS → HOLD
- PPO observado [player_8_log.json seq=131]: PASS → HOLD
- PPO observado [player_8_log.json seq=132]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=141]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=496]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=520]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=141]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=142]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=144]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=145]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=154]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=544]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=154]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=155]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=157]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=166]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=584]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=616]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=166]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=167]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=169]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=170]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=632]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=648]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=664]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=179]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=180]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=181]: PASS → HOLD
- PPO observado [player_8_log.json seq=182]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=672]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=704]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=191]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=192]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=193]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=194]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=720]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=204]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=206]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=207]: PASS → HOLD
- PPO observado [player_8_log.json seq=208]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=217]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=768]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=800]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=217]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=218]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=220]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=221]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=230]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=816]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=230]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=231]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=232]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=233]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=234]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:110:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=243]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=864]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=880]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=888]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=896]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=243]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=244]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=245]: PASS → HOLD
- PPO observado [player_8_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=247]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:110:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=256]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=912]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=952]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=256]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=257]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=258]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=259]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=260]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=11) · PPO actions: 5 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:110:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=960]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=984]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=992]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=269]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=270]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=271]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=272]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=273]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:110:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=282]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1008]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1024]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1032]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1040]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=282]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=283]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=284]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=286]: PASS → HOLD
- Outcome observado: placement=8 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
