<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: 3b8c9e52-92ae-45a8-b2a4-02c9474e405b
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 41 / 7
- Último step concluído: 143
- Jogadores ainda vivos: 4

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 241

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 1030 | sim |
| Economic Controller | 782 | sim |
| Economy evidence records | 1030 | sim |
| Economy evidence valid | 836 | sim |
| Board evidence records | 1030 | sim |
| Board evidence valid | 836 | sim |
| Item evidence records | 1030 | sim |
| Item evidence valid | 836 | sim |
| Unit Priority | 1030 | sim |
| Lineup Planner | 1030 | sim |
| Composition Intelligence | 1030 | sim |
| Action Evaluator baseline | 782 | sim |
| Contextual Action Evaluator | 782 | sim |
| Ações PPO observadas | 555 | sim |
| Outcomes | 241 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 836
- Divergências baseline × contextual nesses snapshots: 70
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 790.
- Pares contexto/ação com identidade exata: 553.
- Pares exatos com Evaluator disponível: 363.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 232 | 44 | 188 | 558 |
| Contextual | 328 | 76 | 252 | 462 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 555 |
| Contextual | 0 | 0 | 0 | 555 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 3 | 41 | 188 | 558 |
| Contextual | 32 | 44 | 252 | 462 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BOARD | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BOARD | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BOARD | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |

#### Exemplos — Contextual

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BENCH | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| SELL | SELL_UNIT | 6 | HOLD | incompatible |

## Timeline correlacionada

### Jogador 1 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=9]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=17]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=33]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=49]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=13]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=57]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=81]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=65]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=73]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=81]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=24]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=89]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=113]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=97]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=105]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=113]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=34]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=35]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=45]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=121]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=145]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=129]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=145]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=45]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=153]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=177]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=161]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=56]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=57]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=185]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=193]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=201]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=68]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=217]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=241]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=225]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=78]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=79]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=249]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=273]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=257]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=265]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=89]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=90]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=281]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=297]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=100]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=101]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=102]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=321]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=329]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=112]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=113]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=353]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=361]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=123]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=124]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=134]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=385]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=134]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=136]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=417]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=425]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=441]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=147]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=148]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=449]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=158]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=159]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=481]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=505]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=169]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=170]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=180]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=181]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=545]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=561]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=192]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=193]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=203]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=577]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=203]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=204]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=214]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=609]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=617]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=617]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=214]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=215]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=225]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=639]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=651]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=225]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=226]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=227]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=668]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=238]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=239]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=240]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=250]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=693]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=703]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=250]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=251]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=252]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=718]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=733]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=262]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=263]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=264]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=743]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=274]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=275]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=285]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=763]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=783]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=773]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=778]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=783]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=285]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=286]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=287]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=788]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=803]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=297]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=298]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=299]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=812]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=828]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=824]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=310]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=311]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=312]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=322]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=832]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=844]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=322]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=323]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=333]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=848]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=860]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=860]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=333]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=334]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=344]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=864]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=344]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=345]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=348]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=360]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=883]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=886]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=889]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=895]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=360]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=361]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=362]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=372]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=898]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=910]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=907]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=910]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=372]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=373]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=375]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 34 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=385]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=913]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=916]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=922]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=919]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=922]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=385]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=386]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 35 (same_player_round)
- Strategic reviews únicos: 3 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=396]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=925]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=940]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=934]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=396]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=398]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=399]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=400]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 36 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=410]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=943]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=955]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=949]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=952]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=955]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=410]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=411]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=413]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=423]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=958]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=964]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=967]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=970]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=423]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=424]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=426]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 38 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=436]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=973]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=985]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=979]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=982]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=985]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=436]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=437]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=438]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 39 (same_player_round)
- Strategic reviews únicos: 3 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=449]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=988]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=991]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=997]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1000]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1003]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=449]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=450]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=451]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=452]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=463]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1006]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1009]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1012]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1015]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=463]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_1_log.json seq=464]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=465]: BUY_XP → BUY_XP
- Outcome observado: placement=3 (correlação, não causalidade)

### Jogador 2 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 2 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=10]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=2]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=10]: baseline=HOLD · contextual=MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=18]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=34]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=50]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=58]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=66]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=74]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=82]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=23]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=24]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=90]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=98]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=106]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=114]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=34]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=35]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=45]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=122]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=130]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=146]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=45]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=46]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=154]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=162]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=56]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=57]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=186]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=194]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=202]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=68]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=218]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=226]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=78]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=79]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=250]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=258]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=266]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=89]: REROLL → REROLL
- PPO observado [player_2_log.json seq=91]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=282]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=298]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=102]: REROLL → REROLL
- PPO observado [player_2_log.json seq=104]: REROLL → REROLL
- PPO observado [player_2_log.json seq=106]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=322]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=330]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=117]: REROLL → REROLL
- PPO observado [player_2_log.json seq=119]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=130]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=354]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=362]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=130]: REROLL → REROLL
- PPO observado [player_2_log.json seq=132]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=143]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=386]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=143]: REROLL → REROLL
- PPO observado [player_2_log.json seq=145]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=156]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=418]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=156]: REROLL → REROLL
- PPO observado [player_2_log.json seq=158]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=450]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=474]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=169]: REROLL → REROLL
- PPO observado [player_2_log.json seq=171]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=482]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=182]: REROLL → REROLL
- PPO observado [player_2_log.json seq=184]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=195]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=195]: REROLL → REROLL
- PPO observado [player_2_log.json seq=197]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=208]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=546]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=208]: REROLL → REROLL
- PPO observado [player_2_log.json seq=210]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1
- Strategic Planner [shadow_planning seq=221]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=578]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=221]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=222]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1, native-candidate-set:v1:1:1:20:78:native:Florescer:56,41,26,3,13,66,51,36@2
- Strategic Planner [shadow_planning seq=232]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=610]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=618]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=610]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=618]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=232]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=233]: MOVE_BENCH → MOVE
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 3 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=3]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=11]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=19]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=35]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=35]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=51]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=13]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=59]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=67]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=75]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=83]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=23]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=24]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=91]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=99]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=107]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=115]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=34]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=35]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=45]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=123]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=147]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=131]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=147]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=45]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=155]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=163]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=56]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=57]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=187]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=211]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=195]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=203]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=68]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=219]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=227]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=78]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=79]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=251]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=259]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=267]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=89]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=90]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=283]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=299]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=101]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=103]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=323]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=331]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=113]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=114]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=355]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=363]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=124]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=125]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=387]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=135]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=136]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=419]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=443]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=146]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=147]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=451]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=475]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=157]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=158]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=483]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=168]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=169]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=179]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=180]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=190]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=547]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=563]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=190]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=191]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=579]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=201]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=202]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=611]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=619]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=212]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=213]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=640]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=664]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=223]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=224]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=225]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=237]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=669]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=237]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=240]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=241]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=252]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=694]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=704]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=704]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=252]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=253]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=254]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=264]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=719]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=729]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=734]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=264]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=265]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=266]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=276]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=744]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=276]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=277]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=287]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=764]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=774]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=784]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=287]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=288]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=289]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=789]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=799]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=299]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=300]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=301]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=311]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=813]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=829]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=821]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=825]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=311]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=312]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=313]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=833]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=323]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=324]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=334]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=849]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=861]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=861]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=334]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=335]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 31 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=345]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=865]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=881]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=345]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=346]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=347]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=357]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=884]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=890]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=890]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=893]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=896]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=357]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=358]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=359]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=369]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=899]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=911]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=905]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=908]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=369]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=370]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=371]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=381]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=914]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=920]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=923]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=381]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=382]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 35 (same_player_round)
- Strategic reviews únicos: 3 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=392]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=926]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=941]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=392]: SELL → SELL
- PPO observado [player_3_log.json seq=394]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=395]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=396]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1
- Strategic Planner [shadow_planning seq=406]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=944]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=950]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=953]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=406]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=407]: SELL → SELL
- PPO observado [player_3_log.json seq=410]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 37 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1, native-candidate-set:v1:1:2:37:159:native:Florescer:41,51,56,26,3,66,36,13@2
- Strategic Planner [shadow_planning seq=420]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=959]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=962]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=965]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=968]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=971]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=420]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=421]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=422]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:37:159:native:Florescer:41,51,56,26,3,66,36,13@2
- Strategic Planner [shadow_planning seq=433]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=974]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=980]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=983]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=986]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=433]: SELL → SELL
- PPO observado [player_3_log.json seq=434]: SELL → SELL
- PPO observado [player_3_log.json seq=435]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 39 (same_player_round)
- Strategic reviews únicos: 4 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:37:159:native:Florescer:41,51,56,26,3,66,36,13@2, native-candidate-set:v1:1:2:39:169:native:Enfeitiçador:41,28,20,30,3,11,55@3
- Strategic Planner [shadow_planning seq=445]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=989]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=992]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=1004]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=998]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1001]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=1004]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=445]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=446]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=447]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=448]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:39:169:native:Enfeitiçador:41,28,20,30,3,11,55@3
- Strategic Planner [shadow_planning seq=458]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1007]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1013]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1016]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1018]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=458]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=459]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=460]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:39:169:native:Enfeitiçador:41,28,20,30,3,11,55@3
- Strategic Planner [shadow_planning seq=470]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1020]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1024]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1026]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=1028]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=470]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=472]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=473]: SELL → SELL
- PPO observado [player_3_log.json seq=474]: SELL → SELL
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 4 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 2 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=12]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=4]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=12]: baseline=MOVE · contextual=MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=20]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=36]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=52]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=13]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=60]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=68]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=76]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=84]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_4_log.json seq=24]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=92]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=100]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=108]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=116]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=34]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=35]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=124]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=132]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=148]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=47]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=156]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=180]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=164]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=57]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=58]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=188]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=196]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=204]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=68]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=69]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=220]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=244]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=228]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=79]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=80]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=252]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=260]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=268]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=90]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=91]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=102]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=284]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=300]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=102]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=103]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=104]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=324]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=332]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=114]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=115]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=356]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=125]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=126]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=388]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=404]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=136]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=137]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=420]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=147]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=148]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=452]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=476]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=158]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=160]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=484]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=170]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=172]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=540]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=182]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=183]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=548]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=556]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=193]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=194]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=580]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=204]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=205]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=612]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=620]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=215]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=216]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=641]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=647]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=665]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=226]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=227]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=228]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=670]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=238]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=239]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=240]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=250]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=695]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=250]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=251]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=252]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=262]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=720]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=730]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=735]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=262]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=263]: SELL → SELL
- PPO observado [player_4_log.json seq=264]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=274]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=745]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=274]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=275]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=285]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=765]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=775]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=285]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=286]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=287]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=297]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=790]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=800]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=297]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=298]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=300]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=814]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=822]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=830]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=310]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=311]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=312]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=323]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=834]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=323]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=324]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=334]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=850]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=862]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=334]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=335]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=345]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=866]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=345]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=346]: SELL → SELL
- PPO observado [player_4_log.json seq=347]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=357]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=885]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=891]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=894]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=357]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=358]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=360]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=371]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=900]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=906]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=909]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=371]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_4_log.json seq=372]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=374]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=384]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=915]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=921]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=924]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=384]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=385]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=395]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=927]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=395]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=397]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=399]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=401]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=411]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=945]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=951]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=954]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=411]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=412]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=413]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=424]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=960]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=966]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=969]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=972]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=424]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=425]: SELL → SELL
- PPO observado [player_4_log.json seq=428]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=438]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=975]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=981]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=984]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=987]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=438]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=439]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=440]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=450]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=990]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=999]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1002]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1005]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=450]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=451]: SELL → SELL
- PPO observado [player_4_log.json seq=452]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=453]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=463]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1008]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1014]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1017]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1019]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=463]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_4_log.json seq=464]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=465]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 41 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:1:2:native:Colosso:7,13,15,22,72,40,42@1
- Strategic Planner [shadow_planning seq=475]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=1021]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1027]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1029]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=1030]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=475]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=476]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=477]: SELL → SELL
- PPO observado [player_4_log.json seq=478]: BUY → BUY_UNIT
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 5 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=5]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=13]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 4 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=21]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=37]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=53]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=37]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=53]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=12]: SELL → SELL
- PPO observado [player_5_log.json seq=13]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=61]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=85]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=69]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=77]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=85]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=23]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=24]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=93]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=101]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=109]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=117]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=34]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=35]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=45]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=125]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=149]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=133]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=149]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=45]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=157]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=165]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=56]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=57]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=189]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=213]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=197]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=205]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=68]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=221]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=229]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=78]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=79]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=253]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=277]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=261]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=269]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=89]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=90]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=285]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=317]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=301]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=100]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=101]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=102]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=325]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=349]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=333]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=112]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=113]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=357]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=123]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=124]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=389]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=413]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=135]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=137]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=421]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=147]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=149]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=160]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=453]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=160]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=161]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=485]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=171]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=172]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=183]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=184]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=194]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=549]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=573]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=565]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=194]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=195]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=205]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=581]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=605]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=205]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_5_log.json seq=206]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=613]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=621]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=629]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=216]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=217]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=642]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=666]: baseline=HOLD · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=227]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=228]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=229]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=239]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=671]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=691]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=239]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=240]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=241]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=696]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=HOLD · contextual=HOLD
- PPO observado [player_5_log.json seq=251]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=252]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=253]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=263]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=721]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=731]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=736]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=263]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=264]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=265]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=275]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=746]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=761]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=761]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=275]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=276]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=286]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=766]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=786]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=776]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=286]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=287]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_5_log.json seq=288]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1
- Strategic Planner [shadow_planning seq=298]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=791]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=801]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=298]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=299]: BUY_XP → BUY_XP
- PPO observado [player_5_log.json seq=300]: MOVE_BOARD → MOVE
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 6 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=6]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=14]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=22]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=54]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=38]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=54]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=13]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=62]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=70]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=78]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=86]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=23]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=24]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=94]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=102]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=110]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=118]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=34]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=35]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=45]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=126]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=134]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=150]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=45]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=158]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=166]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=56]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=57]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=190]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=198]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=206]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=68]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=222]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=230]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=78]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=79]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=254]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=262]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=270]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=89]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=90]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=286]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=302]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=100]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=101]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=102]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=326]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=334]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=112]: REROLL → REROLL
- PPO observado [player_6_log.json seq=114]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=358]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=366]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=125]: REROLL → REROLL
- PPO observado [player_6_log.json seq=127]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=390]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=138]: REROLL → REROLL
- PPO observado [player_6_log.json seq=140]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=151]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=422]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=446]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=151]: REROLL → REROLL
- PPO observado [player_6_log.json seq=153]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=164]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=454]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=478]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=164]: REROLL → REROLL
- PPO observado [player_6_log.json seq=166]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=177]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=486]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=177]: REROLL → REROLL
- PPO observado [player_6_log.json seq=179]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=190]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=190]: REROLL → REROLL
- PPO observado [player_6_log.json seq=192]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=203]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=550]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=566]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=203]: REROLL → REROLL
- PPO observado [player_6_log.json seq=205]: REROLL → REROLL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=216]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=582]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=216]: REROLL → REROLL
- PPO observado [player_6_log.json seq=218]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1
- Strategic Planner [shadow_planning seq=228]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=614]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=614]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=630]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=228]: REROLL → REROLL
- PPO observado [player_6_log.json seq=230]: BUY → BUY_UNIT
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 7 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 2 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=15]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=7]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=15]: baseline=MOVE · contextual=MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=23]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=55]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=39]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=55]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_7_log.json seq=13]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=63]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=71]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=71]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=79]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=87]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=23]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=24]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=95]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=103]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=111]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=119]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=35]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=127]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=135]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=151]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=47]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=159]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=183]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=167]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=57]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=58]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=191]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=199]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=199]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=207]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=68]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=69]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=223]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=231]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=79]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=80]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=255]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=263]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=271]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=90]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=91]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=287]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=303]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=101]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=102]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=103]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=113]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=327]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=335]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=113]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=114]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=359]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=367]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=124]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=125]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=135]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=391]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=135]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=136]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=146]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=423]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=447]: baseline=BUY_UNIT · contextual=MOVE
- PPO observado [player_7_log.json seq=146]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=147]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=157]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=455]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=BUY_UNIT · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=479]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=157]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=158]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=168]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=487]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=HOLD · contextual=MOVE
- PPO observado [player_7_log.json seq=168]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=169]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=179]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=180]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=190]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=551]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=190]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=191]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=583]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=HOLD · contextual=MOVE
- PPO observado [player_7_log.json seq=201]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=202]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=615]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=631]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=212]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=213]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=643]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=661]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=667]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=223]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=224]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=225]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=235]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=672]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=BUY_UNIT · contextual=MOVE
- PPO observado [player_7_log.json seq=235]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=236]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=237]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=247]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=697]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=247]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=248]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=249]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=259]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=722]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=732]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=HOLD · contextual=MOVE
- PPO observado [player_7_log.json seq=259]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=260]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=261]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=747]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=762]: baseline=HOLD · contextual=MOVE
- PPO observado [player_7_log.json seq=271]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=272]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=282]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=767]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=777]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=782]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=HOLD · contextual=MOVE
- PPO observado [player_7_log.json seq=282]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=283]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=284]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=294]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=792]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=802]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=BUY_UNIT · contextual=MOVE
- PPO observado [player_7_log.json seq=294]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=295]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=296]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=306]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=815]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=823]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=306]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=307]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=308]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=318]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=835]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=318]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_7_log.json seq=319]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=329]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=851]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=859]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=863]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=329]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=330]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1
- Strategic Planner [shadow_planning seq=340]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=867]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=871]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=340]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=341]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=342]: MOVE_BOARD → MOVE
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 8 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=8]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=16]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=24]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=40]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=56]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=11]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=12]: MOVE_BENCH → MOVE
- PPO observado [player_8_log.json seq=13]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=23]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=64]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=72]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=80]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=88]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=23]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=24]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=34]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=96]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=104]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=112]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=120]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=34]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=35]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=45]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=128]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=152]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=136]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=152]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=45]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_8_log.json seq=46]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=56]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=160]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=184]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=168]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=56]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=57]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=67]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=192]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=200]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=208]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=67]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=68]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=78]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=224]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=248]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=232]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=78]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=79]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=89]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=256]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=280]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=264]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=272]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=89]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=90]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=100]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=288]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=320]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=100]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=101]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=102]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=328]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=352]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=336]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=112]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=113]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=360]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=368]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=123]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=124]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=134]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=392]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=400]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=134]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=135]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=145]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=424]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=448]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=145]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=146]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=156]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=456]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=464]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=156]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=157]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=167]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=488]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=167]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=168]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=178]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=544]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=178]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=179]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=189]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=552]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=576]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=189]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=190]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=200]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=584]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=608]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=200]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=201]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=211]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=616]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=638]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=632]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=211]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=212]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1
- Strategic Planner [shadow_planning seq=222]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=644]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=662]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=222]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=223]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=224]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=6 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
