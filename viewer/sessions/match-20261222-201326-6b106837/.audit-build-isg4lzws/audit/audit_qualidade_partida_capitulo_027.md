<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: 6b106837-db48-4e13-94cd-32ea0c3fbafd
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 41 / 7
- Último step concluído: 122
- Jogadores ainda vivos: 7

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 250

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 947 | sim |
| Economic Controller | 677 | sim |
| Economy evidence records | 947 | sim |
| Economy evidence valid | 831 | sim |
| Board evidence records | 947 | sim |
| Board evidence valid | 831 | sim |
| Item evidence records | 947 | sim |
| Item evidence valid | 831 | sim |
| Unit Priority | 947 | sim |
| Lineup Planner | 947 | sim |
| Composition Intelligence | 947 | sim |
| Action Evaluator baseline | 677 | sim |
| Contextual Action Evaluator | 677 | sim |
| Ações PPO observadas | 704 | sim |
| Outcomes | 250 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 831
- Divergências baseline × contextual nesses snapshots: 153
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 685.
- Pares contexto/ação com identidade exata: 685.
- Pares exatos com Evaluator disponível: 465.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 357 | 159 | 198 | 328 |
| Contextual | 435 | 188 | 247 | 250 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 704 |
| Contextual | 0 | 0 | 0 | 704 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 159 | 198 | 328 |
| Contextual | 26 | 162 | 247 | 250 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 6 | HOLD | partial_compatibility |
| PASS | HOLD | 5 | DEPLOY_OR_MOVE | incompatible |
| PASS | HOLD | 5 | DEPLOY_OR_MOVE | incompatible |
| PASS | HOLD | 5 | DEPLOY_OR_MOVE | incompatible |

#### Exemplos — Contextual

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BENCH | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 6 | HOLD | incompatible |

## Timeline correlacionada

### Jogador 1 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=9]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=17]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=25]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=33]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=49]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=57]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=65]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=73]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=81]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=97]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=105]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=34]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=113]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=121]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=129]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=45]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=46]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=55]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=145]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=153]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=161]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=55]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=56]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=57]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=66]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=177]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=185]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=193]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=201]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=66]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=67]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=69]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=209]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=217]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=225]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=78]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=80]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=233]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=249]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=257]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=89]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=91]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=92]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=265]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=289]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=101]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=102]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=103]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=297]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=321]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=112]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=113]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=114]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=329]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=353]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=123]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=124]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=125]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=134]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=361]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=385]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=134]: SELL → SELL
- PPO observado [player_1_log.json seq=135]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=137]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=393]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=146]: SELL → SELL
- PPO observado [player_1_log.json seq=148]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=417]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=441]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=441]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=157]: SELL → SELL
- PPO observado [player_1_log.json seq=159]: SELL → SELL
- PPO observado [player_1_log.json seq=160]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=449]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=473]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=169]: SELL → SELL
- PPO observado [player_1_log.json seq=170]: SELL → SELL
- PPO observado [player_1_log.json seq=171]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=481]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=505]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=180]: SELL → SELL
- PPO observado [player_1_log.json seq=182]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=513]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=192]: SELL → SELL
- PPO observado [player_1_log.json seq=193]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=537]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=561]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=545]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=561]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=202]: SELL → SELL
- PPO observado [player_1_log.json seq=203]: SELL → SELL
- PPO observado [player_1_log.json seq=205]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=214]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=569]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=577]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=214]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=216]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=217]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=601]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=625]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=609]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=226]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=227]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=229]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=633]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=649]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=238]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=239]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=248]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=657]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=681]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=665]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=673]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=248]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=249]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=250]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=259]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=688]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=702]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=702]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=259]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=261]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=270]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=709]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=730]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=730]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=270]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=271]: SELL → SELL
- PPO observado [player_1_log.json seq=273]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=282]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=737]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=751]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=282]: SELL → SELL
- PPO observado [player_1_log.json seq=283]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=292]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=757]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=763]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=292]: SELL → SELL
- PPO observado [player_1_log.json seq=293]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=295]: PASS → HOLD
- Outcome observado: placement=6 (correlação, não causalidade)

### Jogador 2 · round 1 (same_player_round)
- Strategic reviews únicos: 3 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=10]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=2]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=10]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=18]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=26]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=34]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=50]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=58]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=66]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=74]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=82]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=98]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=106]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=34]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=114]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=122]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=130]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=45]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=46]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=55]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=146]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=170]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=154]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=162]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=55]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=56]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=57]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=66]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=178]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=186]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=194]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=202]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=66]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=67]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=68]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=210]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=218]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=226]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=77]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=79]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=88]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=234]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=258]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=250]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=258]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=88]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=89]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=90]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=99]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=266]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=290]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=290]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=99]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=100]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=101]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=110]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=298]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=322]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=322]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=110]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=111]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=112]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=121]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=330]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=354]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=354]: baseline=HOLD · contextual=MOVE
- PPO observado [player_2_log.json seq=121]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=122]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=123]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=132]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=362]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=386]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=132]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=135]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=136]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=145]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=394]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=145]: SELL → SELL
- PPO observado [player_2_log.json seq=148]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=418]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=442]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=157]: SELL → SELL
- PPO observado [player_2_log.json seq=159]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=160]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=450]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=474]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=474]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=169]: SELL → SELL
- PPO observado [player_2_log.json seq=170]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=171]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=482]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=490]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=506]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=180]: SELL → SELL
- PPO observado [player_2_log.json seq=181]: SELL → SELL
- PPO observado [player_2_log.json seq=182]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=514]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=191]: SELL → SELL
- PPO observado [player_2_log.json seq=192]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=538]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=546]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=201]: SELL → SELL
- PPO observado [player_2_log.json seq=202]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=203]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=570]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=578]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=212]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=213]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=214]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=602]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=610]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=223]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=225]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=226]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=634]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=235]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=237]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=246]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=658]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=666]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=674]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=246]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=248]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=689]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=703]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=257]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=258]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=267]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=710]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=731]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=267]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=268]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=269]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=278]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=738]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=278]: SELL → SELL
- PPO observado [player_2_log.json seq=280]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=289]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=758]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=764]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=775]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=289]: SELL → SELL
- PPO observado [player_2_log.json seq=290]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=291]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=300]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=780]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=300]: SELL → SELL
- PPO observado [player_2_log.json seq=302]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=303]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=312]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=799]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=312]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=314]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 30 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:62:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:1:30:110:native:Enfeitiçador:41,11,20,28,3,55,30@3
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=815]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=819]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=827]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=819]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=823]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=323]: SELL → SELL
- PPO observado [player_2_log.json seq=324]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=325]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 31 (same_player_round)
- Strategic reviews únicos: 4 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:30:110:native:Enfeitiçador:41,11,20,28,3,55,30@3, native-candidate-set:v1:1:1:31:117:native:Florescer:41,26,56,36,3,51,66,13@4
- Strategic Planner [shadow_planning seq=334]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=830]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=833]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=842]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=334]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=335]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=336]: MOVE_BENCH → MOVE
- PPO observado [player_2_log.json seq=337]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:31:117:native:Florescer:41,26,56,36,3,51,66,13@4
- Strategic Planner [shadow_planning seq=346]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=845]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=848]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=851]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=346]: SELL → SELL
- PPO observado [player_2_log.json seq=347]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=348]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:33:122:native:Enfeitiçador:41,11,20,28,3,55,30@5
- Strategic Planner [shadow_planning seq=357]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=857]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=866]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=860]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=863]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=866]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=357]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=358]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=359]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 4 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:33:122:native:Enfeitiçador:41,11,20,28,3,55,30@5, native-candidate-set:v1:1:1:34:127:native:Florescer:41,26,56,3,66,36,51,13@6
- Strategic Planner [shadow_planning seq=368]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=869]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=872]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_2_log.json seq=368]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=369]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=370]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_2_log.json seq=372]: PASS → HOLD
- Outcome observado: placement=3 (correlação, não causalidade)

### Jogador 3 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=3]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=11]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=19]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=43]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=27]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=35]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=HOLD · contextual=MOVE
- PPO observado [player_3_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=51]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=59]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=67]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=75]: baseline=HOLD · contextual=MOVE
- PPO observado [player_3_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=83]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=99]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=107]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=34]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=115]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=139]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=123]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=131]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=47]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=147]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=155]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=163]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=56]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=58]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=179]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=203]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=187]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=195]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=203]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=69]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=211]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=219]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=227]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=79]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=80]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=235]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=259]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=251]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=259]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=89]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=91]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=267]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=291]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=291]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=100]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=101]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=102]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=111]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=299]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=323]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=323]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=111]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=112]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=113]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=122]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=331]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=355]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=122]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=124]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=125]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=134]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=363]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=387]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=387]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=134]: PASS → HOLD
- PPO observado [player_3_log.json seq=135]: PASS → HOLD
- PPO observado [player_3_log.json seq=136]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=145]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=395]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=411]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=145]: PASS → HOLD
- PPO observado [player_3_log.json seq=146]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=155]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=419]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=443]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=155]: SELL → SELL
- PPO observado [player_3_log.json seq=156]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=157]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=166]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=451]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=459]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=475]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=475]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=166]: SELL → SELL
- PPO observado [player_3_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=169]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=178]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=483]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=507]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=178]: SELL → SELL
- PPO observado [player_3_log.json seq=180]: SELL → SELL
- PPO observado [player_3_log.json seq=181]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=190]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=515]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=190]: SELL → SELL
- PPO observado [player_3_log.json seq=191]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=200]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=539]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=547]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=563]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=200]: SELL → SELL
- PPO observado [player_3_log.json seq=201]: SELL → SELL
- PPO observado [player_3_log.json seq=202]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=211]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=571]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=579]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=211]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=212]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=213]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=603]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=611]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=222]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=223]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=224]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=635]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=643]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=233]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=234]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=243]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=659]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=667]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=675]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=243]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=244]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=245]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=254]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=690]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=697]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=704]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=254]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=255]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=711]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=732]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=264]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=266]: SELL → SELL
- PPO observado [player_3_log.json seq=268]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=739]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=277]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=279]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=759]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=765]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=776]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=288]: SELL → SELL
- PPO observado [player_3_log.json seq=290]: SELL → SELL
- PPO observado [player_3_log.json seq=291]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:16:58:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=300]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=781]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=300]: SELL → SELL
- PPO observado [player_3_log.json seq=301]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=303]: PASS → HOLD
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 4 · round 1 (same_player_round)
- Strategic reviews únicos: 3 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=12]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=4]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=12]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=20]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=28]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=36]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=52]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=60]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=68]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=76]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=84]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=100]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=108]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=34]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=116]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=140]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=124]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=132]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=45]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=47]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=148]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=156]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=164]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=56]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=59]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=180]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=188]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=196]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=204]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=69]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=70]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=212]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=220]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=228]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=79]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=82]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=91]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=236]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=252]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=260]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=91]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=93]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=94]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=268]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=292]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=103]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=104]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=105]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=300]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=324]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=324]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=114]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=115]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=116]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=332]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=356]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=125]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=126]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=127]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=364]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=388]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=136]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=137]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=138]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=396]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=412]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=147]: SELL → SELL
- PPO observado [player_4_log.json seq=150]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=420]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=444]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=159]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=160]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=161]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=452]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=476]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=170]: SELL → SELL
- PPO observado [player_4_log.json seq=171]: SELL → SELL
- PPO observado [player_4_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=484]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=182]: SELL → SELL
- PPO observado [player_4_log.json seq=183]: SELL → SELL
- PPO observado [player_4_log.json seq=185]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=516]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=194]: SELL → SELL
- PPO observado [player_4_log.json seq=195]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=540]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=564]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=548]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=204]: SELL → SELL
- PPO observado [player_4_log.json seq=205]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=206]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=572]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=596]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=580]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=215]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=216]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=217]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=604]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=628]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=612]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=226]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=228]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=229]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=636]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=644]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=238]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=240]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=660]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=668]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=676]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=249]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=250]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=252]: PASS → HOLD
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 5 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=5]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=13]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=21]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=45]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=29]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=37]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=53]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=77]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=61]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=69]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=77]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=85]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=101]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=109]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=34]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=117]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=141]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=125]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=133]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=45]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=46]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=55]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=149]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=173]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=157]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=165]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=55]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=56]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=57]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=66]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=181]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=189]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=197]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=205]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=66]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=68]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=69]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=213]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=229]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=221]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=229]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=78]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=79]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=88]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=237]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=261]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=253]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=261]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=88]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=89]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=90]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=99]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=269]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=293]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=293]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=99]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=100]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=101]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=110]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=301]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=309]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=325]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=110]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=111]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=112]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=121]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=333]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=357]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=121]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=122]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=123]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=132]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=365]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=389]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=132]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=133]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=134]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=397]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=143]: SELL → SELL
- PPO observado [player_5_log.json seq=145]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=154]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=421]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=445]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=154]: SELL → SELL
- PPO observado [player_5_log.json seq=155]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=156]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=165]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=453]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=477]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=165]: SELL → SELL
- PPO observado [player_5_log.json seq=166]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=167]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=485]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=176]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=178]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=179]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=188]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=533]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=517]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=188]: SELL → SELL
- PPO observado [player_5_log.json seq=190]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=541]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=549]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=565]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=199]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_5_log.json seq=200]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=201]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=573]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=581]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=210]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=211]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=212]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=221]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=605]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=613]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=621]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=629]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=221]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=222]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=223]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=637]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=232]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=233]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=242]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=661]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=669]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=677]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=242]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=243]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=244]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=691]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=698]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=253]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=254]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=263]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=712]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=733]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=726]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=733]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=263]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=264]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=265]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=740]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=754]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=274]: SELL → SELL
- PPO observado [player_5_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=760]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=777]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=766]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=777]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=284]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_5_log.json seq=285]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=286]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=295]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=782]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=295]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=296]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=297]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=306]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=800]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=306]: SELL → SELL
- PPO observado [player_5_log.json seq=307]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_5_log.json seq=308]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 3 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:6:native:Florescer:13,26,3,56,41,66,36,51@1
- Strategic Planner [shadow_planning seq=317]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=816]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=824]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=317]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_5_log.json seq=318]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=320]: PASS → HOLD
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 6 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=6]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=14]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=22]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=46]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=30]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=38]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=54]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=62]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=70]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=78]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=86]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=110]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=102]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=110]: baseline=HOLD · contextual=MOVE
- PPO observado [player_6_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=34]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=118]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=126]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=134]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=45]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=46]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=55]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=150]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=174]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=158]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=166]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=55]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=56]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=57]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=66]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=182]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=206]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=190]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=198]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=206]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=66]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=67]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=68]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=214]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=222]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=230]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=77]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=78]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=238]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=262]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=254]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=262]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=87]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=88]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=89]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=98]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=270]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=294]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=98]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=100]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=101]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=110]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=302]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=326]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=326]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=110]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=111]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=112]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=121]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=334]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=358]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=358]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=121]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=122]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=123]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=132]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=366]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=390]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=390]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=132]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=133]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=134]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=398]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=143]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=144]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=153]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=422]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=430]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=446]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=446]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=153]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=154]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=155]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=454]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=478]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=164]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=165]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=166]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=175]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=486]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=175]: SELL → SELL
- PPO observado [player_6_log.json seq=176]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=177]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=186]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=518]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=186]: SELL → SELL
- PPO observado [player_6_log.json seq=187]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=196]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=542]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=550]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=566]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=196]: SELL → SELL
- PPO observado [player_6_log.json seq=197]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=198]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=207]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=574]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=582]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=207]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=208]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=209]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=218]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=606]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=614]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=630]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=218]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=219]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=220]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=229]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=638]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=646]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=229]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=230]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=239]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=662]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=670]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=239]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=240]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=241]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=250]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=692]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=699]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=250]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=251]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=713]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=727]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=734]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=260]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=261]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=262]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:15:54:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=741]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=748]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=755]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=271]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=272]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=761]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=767]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=773]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=778]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=281]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=282]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=283]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=292]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=783]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=797]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=292]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=293]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=294]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=801]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=303]: SELL → SELL
- PPO observado [player_6_log.json seq=304]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=305]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=817]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=821]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=825]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=314]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=315]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=316]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=325]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=831]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=325]: SELL → SELL
- PPO observado [player_6_log.json seq=326]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=327]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=328]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=337]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=846]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=849]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=337]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=338]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=339]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=348]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=858]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=861]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=864]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=867]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=348]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=349]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=350]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=359]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=870]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=359]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=360]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_6_log.json seq=361]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=362]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=371]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=883]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=887]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=889]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=891]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=371]: SELL → SELL
- PPO observado [player_6_log.json seq=372]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=373]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=374]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=383]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=893]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=HOLD · contextual=HOLD
- PPO observado [player_6_log.json seq=383]: SELL → SELL
- PPO observado [player_6_log.json seq=384]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=385]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=386]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=395]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=903]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=907]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=909]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=395]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=396]: PASS → HOLD
- PPO observado [player_6_log.json seq=397]: PASS → HOLD
- PPO observado [player_6_log.json seq=398]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=407]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=913]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=407]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=408]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=409]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=418]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=921]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=923]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=925]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=927]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=418]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=420]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=421]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=430]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=929]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=430]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=431]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=432]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=433]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 4 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:26:95:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=442]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=939]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_6_log.json seq=442]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=443]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=444]: MOVE_BENCH → MOVE
- PPO observado [player_6_log.json seq=446]: PASS → HOLD
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 7 · round 1 (same_player_round)
- Strategic reviews únicos: 3 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=15]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=7]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=15]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=23]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=31]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=31]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=39]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=55]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=79]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=63]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=71]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=79]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=87]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=111]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=103]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=111]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=34]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=119]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=127]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=135]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=45]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=46]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=55]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=151]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=159]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=167]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=55]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=56]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=58]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=183]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=207]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=191]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=199]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=207]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=67]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=68]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=69]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=215]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=223]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=231]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=78]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=80]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=239]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=255]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=263]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=89]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=90]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=91]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=271]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=295]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=100]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=101]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=102]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=111]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=303]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=327]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=111]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=112]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=113]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=122]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=335]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=359]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=122]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=123]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=124]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=133]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=367]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=391]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=133]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=134]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=135]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=144]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=399]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=144]: SELL → SELL
- PPO observado [player_7_log.json seq=146]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=155]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=423]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=447]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=155]: SELL → SELL
- PPO observado [player_7_log.json seq=157]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=158]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=167]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=455]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=479]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=167]: SELL → SELL
- PPO observado [player_7_log.json seq=168]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=169]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=178]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=487]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=178]: SELL → SELL
- PPO observado [player_7_log.json seq=179]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=180]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=189]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=519]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=189]: SELL → SELL
- PPO observado [player_7_log.json seq=190]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=199]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=543]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=551]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=199]: SELL → SELL
- PPO observado [player_7_log.json seq=200]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=201]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=575]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=583]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=210]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=211]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=212]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=221]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=607]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=615]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=631]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=221]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=222]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=223]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=639]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=655]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=639]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=232]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=233]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=242]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=663]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=686]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=671]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=242]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=243]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=244]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=693]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=700]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=253]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=254]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=263]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=714]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=735]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=263]: SELL → SELL
- PPO observado [player_7_log.json seq=264]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=265]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 4 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1, native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=742]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=749]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=756]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=274]: SELL → SELL
- PPO observado [player_7_log.json seq=275]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=284]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=762]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=768]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=774]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=284]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=285]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=286]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=295]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=784]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=798]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=295]: SELL → SELL
- PPO observado [player_7_log.json seq=296]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=297]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=306]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=802]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=814]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=306]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=307]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=308]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=317]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=818]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=822]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=317]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=318]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=319]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=328]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=832]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=328]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=329]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=330]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=331]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=340]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=847]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=850]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=340]: SELL → SELL
- PPO observado [player_7_log.json seq=341]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=342]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=351]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=859]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=862]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=865]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=868]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=351]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=352]: SELL → SELL
- PPO observado [player_7_log.json seq=353]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=871]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=362]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=363]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=364]: SELL → SELL
- PPO observado [player_7_log.json seq=365]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 35 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=374]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=884]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=892]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=888]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=890]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=374]: PASS → HOLD
- PPO observado [player_7_log.json seq=375]: PASS → HOLD
- PPO observado [player_7_log.json seq=376]: PASS → HOLD
- PPO observado [player_7_log.json seq=377]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 36 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=386]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=894]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=902]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=386]: PASS → HOLD
- PPO observado [player_7_log.json seq=387]: PASS → HOLD
- PPO observado [player_7_log.json seq=388]: PASS → HOLD
- PPO observado [player_7_log.json seq=389]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 37 (same_player_round)
- Strategic reviews únicos: 3 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=398]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=904]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=912]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=908]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=910]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=398]: PASS → HOLD
- PPO observado [player_7_log.json seq=399]: PASS → HOLD
- PPO observado [player_7_log.json seq=400]: PASS → HOLD
- PPO observado [player_7_log.json seq=401]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 38 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=410]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=914]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=920]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=920]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=410]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=411]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=412]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=421]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=922]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=924]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=926]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=928]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=421]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=422]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=423]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=432]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=930]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=934]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=432]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=433]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=434]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=435]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:26:95:native:Florescer:41,3,56,26,66,36,51,13@2
- Strategic Planner [shadow_planning seq=444]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=940]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=HOLD · contextual=HOLD
- PPO observado [player_7_log.json seq=444]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=445]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=446]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=447]: PASS → HOLD
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 8 · round 1 (same_player_round)
- Strategic reviews únicos: 2 (observações=3) · PPO actions: 1 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=2]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=8]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=16]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=2]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=24]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=32]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=40]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=56]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=64]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=72]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=80]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=24]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=88]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=112]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=104]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=112]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=33]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=34]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=35]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=120]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=144]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=128]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=136]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=HOLD · contextual=MOVE
- PPO observado [player_8_log.json seq=44]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=45]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=46]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=55]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=152]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=176]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=160]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=168]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=55]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=56]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=57]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=66]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=184]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=192]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=200]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=208]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=66]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=67]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=68]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=77]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=216]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=224]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=232]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=77]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=78]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=240]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=256]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=264]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=87]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=88]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=89]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=98]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=272]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=296]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=98]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=99]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=100]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=109]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=304]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=328]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=109]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=111]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=112]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=121]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=336]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=360]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=121]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=122]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=123]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=132]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=368]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=392]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=132]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=133]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=134]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=400]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=143]: SELL → SELL
- PPO observado [player_8_log.json seq=144]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=153]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=424]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=153]: SELL → SELL
- PPO observado [player_8_log.json seq=154]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=155]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=456]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=480]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=164]: SELL → SELL
- PPO observado [player_8_log.json seq=166]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=167]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=176]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=488]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=512]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=176]: SELL → SELL
- PPO observado [player_8_log.json seq=177]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=178]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=187]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=536]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=520]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=187]: SELL → SELL
- PPO observado [player_8_log.json seq=188]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=197]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=544]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=568]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=552]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=197]: SELL → SELL
- PPO observado [player_8_log.json seq=198]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=199]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:73:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=208]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=576]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=584]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=600]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=584]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=HOLD · contextual=HOLD
- PPO observado [player_8_log.json seq=208]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=209]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=210]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 4 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:20:73:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:7:21:78:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=219]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=608]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=624]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=632]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=616]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=632]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=219]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=221]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=222]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:78:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=231]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=640]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=656]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=640]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=648]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=231]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=233]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:78:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=242]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=664]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=672]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=242]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=243]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=244]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:78:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=253]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=694]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=701]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=253]: SELL → SELL
- PPO observado [player_8_log.json seq=254]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:78:native:Caçador:52,39,56,16,9@3
- Strategic Planner [shadow_planning seq=263]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=715]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=729]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=736]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_8_log.json seq=263]: SELL → SELL
- PPO observado [player_8_log.json seq=266]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=267]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 2 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:21:78:native:Caçador:52,39,56,16,9@3, native-candidate-set:v1:1:7:26:95:native:Primordial:52,40,69,49@4
- Strategic Planner [shadow_planning seq=276]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=743]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=750]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=276]: SELL → SELL
- PPO observado [player_8_log.json seq=278]: PASS → HOLD
- Outcome observado: placement=7 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
