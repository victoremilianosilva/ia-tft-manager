<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: 2646580a-16c8-4a54-ad39-10136c73dcfc
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 40 / 7
- Último step concluído: 114
- Jogadores ainda vivos: 4

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 257

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 947 | sim |
| Economic Controller | 611 | sim |
| Economy evidence records | 947 | sim |
| Economy evidence valid | 256 | sim |
| Board evidence records | 947 | sim |
| Board evidence valid | 256 | sim |
| Item evidence records | 947 | sim |
| Item evidence valid | 256 | sim |
| Unit Priority | 947 | sim |
| Lineup Planner | 947 | sim |
| Composition Intelligence | 947 | sim |
| Action Evaluator baseline | 611 | sim |
| Contextual Action Evaluator | 611 | sim |
| Ações PPO observadas | 415 | sim |
| Outcomes | 257 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 256
- Divergências baseline × contextual nesses snapshots: 21
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 619.
- Pares contexto/ação com identidade exata: 413.
- Pares exatos com Evaluator disponível: 413.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 94 | 11 | 83 | 525 |
| Contextual | 397 | 17 | 380 | 222 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 415 |
| Contextual | 0 | 0 | 0 | 415 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 11 | 83 | 525 |
| Contextual | 6 | 11 | 380 | 222 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY_XP | BUY_XP | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY_XP | BUY_XP | 5 | DEPLOY_OR_MOVE | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |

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
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |

## Timeline correlacionada

### Jogador 1 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=1]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=1]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=9]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=17]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=25]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=33]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=49]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=57]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=65]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=73]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=81]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=97]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=105]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=33]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=34]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=113]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=113]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=121]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=129]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=44]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=137]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=145]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=153]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=161]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=169]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=185]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=193]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=66]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=201]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=217]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=225]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=77]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=233]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=249]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=87]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=257]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=257]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=265]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=281]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=289]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=297]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=107]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=305]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=321]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=117]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=329]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=353]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=127]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_1_log.json seq=128]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=361]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=361]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=138]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=385]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=385]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=409]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=417]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=441]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=449]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=473]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=481]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=505]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=513]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=191]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=529]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=545]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=201]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=202]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=561]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=577]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=213]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=593]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=609]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=617]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=649]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=665]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=673]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=680]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=701]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=708]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=729]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=267]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=735]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=753]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=277]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=278]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=759]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=765]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=777]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=288]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=289]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=782]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=797]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=299]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=300]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=802]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=802]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=310]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=311]: MOVE_BOARD → MOVE
- Outcome observado: placement=5 (correlação, não causalidade)

### Jogador 2 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=2]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=2]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=10]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=18]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=26]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=34]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=42]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=50]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=58]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=66]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=74]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=82]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=98]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=106]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=33]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=34]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=114]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=114]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=122]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=130]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=44]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=138]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=146]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=154]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=162]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=170]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=186]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=194]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=66]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=202]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=218]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=226]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=77]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=234]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=250]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=87]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=258]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=258]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=266]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=282]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=290]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=298]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=107]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=306]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=322]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=117]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=330]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=354]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=127]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=128]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=362]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=362]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=138]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=386]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=386]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=410]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=418]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=442]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=450]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=474]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=482]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=506]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=514]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=191]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=530]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=546]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=201]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=202]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=562]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=578]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=213]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=594]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=610]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=618]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=650]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=666]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=8 (correlação, não causalidade)

### Jogador 3 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=3]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=3]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=11]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=19]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=27]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=35]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=51]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=59]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=67]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=75]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=22]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=23]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=83]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=99]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=107]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=33]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=34]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=115]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=115]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=123]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=131]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=44]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=139]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=147]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=155]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=163]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=54]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_3_log.json seq=55]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=171]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=187]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=195]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=65]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=66]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=203]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=219]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=227]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=76]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=77]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=235]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=251]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=87]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=259]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=259]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=267]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=97]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=108]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=283]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=291]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=299]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=108]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=119]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=307]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=323]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=119]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=129]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=331]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=355]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=129]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:2:3:7:native:Devastador:0,21,25,1,29,50@1
- Strategic Planner [shadow_planning seq=139]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=363]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=371]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=363]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=139]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=149]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=387]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=387]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=149]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=411]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=419]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=159]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=161]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=443]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=451]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=171]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=173]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=183]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=475]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=483]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=183]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=507]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=515]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=193]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2
- Strategic Planner [shadow_planning seq=203]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=531]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=547]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=203]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=205]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:14:47:native:Primordial:52,40,69,49@2, native-candidate-set:v1:1:2:21:72:native:Florescer:56,26,41,3,36,51,66,13@3
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=563]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=571]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=587]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=579]: baseline=HOLD · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=215]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=216]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:21:72:native:Florescer:56,26,41,3,36,51,66,13@3, native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=595]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=611]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=611]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=226]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=236]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=619]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=643]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=236]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=237]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=247]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=651]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=667]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=674]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=247]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=248]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=258]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=681]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=702]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=258]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=259]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=709]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=730]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=269]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=270]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=736]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=754]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=280]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=281]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=760]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=766]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=778]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=291]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=292]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=302]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=783]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=302]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=303]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=313]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=803]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=817]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=313]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=314]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=324]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=821]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=825]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=829]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=324]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=325]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=335]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=836]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=845]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=335]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=336]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=346]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=848]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=851]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=346]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=347]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=357]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=860]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=866]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=869]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=872]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=357]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=358]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=359]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=369]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=875]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=884]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=887]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=369]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=370]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=371]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=381]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=890]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=896]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=HOLD · contextual=HOLD
- PPO observado [player_3_log.json seq=381]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=382]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=383]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=393]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=905]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=908]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=393]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=394]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=404]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=917]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=923]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=926]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=929]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=404]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=405]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=406]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 39 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=416]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=931]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=935]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=937]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=939]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=416]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=417]: MOVE_BENCH → MOVE
- PPO observado [player_3_log.json seq=418]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 40 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:22:77:native:Primordial:52,40,49,69@4
- Strategic Planner [shadow_planning seq=428]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=941]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=BUY_XP · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=BUY_XP · contextual=HOLD
- PPO observado [player_3_log.json seq=428]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_3_log.json seq=429]: MOVE_BENCH → MOVE
- Outcome observado: placement=2 (correlação, não causalidade)

### Jogador 4 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=4]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=4]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=12]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=20]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=28]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=36]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=52]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=60]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=68]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=76]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=84]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=100]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=108]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=33]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=34]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=116]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=116]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=124]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=132]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=44]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=140]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=148]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=156]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=164]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=172]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=188]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=196]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=65]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_4_log.json seq=66]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=204]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=220]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=228]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=76]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=77]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=236]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=252]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=87]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=260]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=260]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=268]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=284]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=292]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=300]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=107]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=308]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=324]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=117]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=332]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=356]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=127]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=128]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=364]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=138]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=388]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=388]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=148]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=412]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=420]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=158]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=159]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=444]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=452]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=169]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=179]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=476]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=484]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=179]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=181]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=508]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=516]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=191]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 4 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:14:46:native:Colosso:7,40,72,15,22,42,13@1, native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=532]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=540]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=556]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=548]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=201]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=211]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=564]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=580]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=211]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=221]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=596]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=612]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=612]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=221]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=231]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=620]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=644]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=644]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=231]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=241]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=652]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=668]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=675]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=241]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=251]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=682]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=703]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=251]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=261]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=710]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=731]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=731]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=261]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=737]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=755]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=271]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=761]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=779]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=767]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=773]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=779]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=281]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=784]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=799]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=291]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 30 (same_player_round)
- Strategic reviews únicos: 4 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:20:68:native:Fumegante:43,35,12,19,10@2, native-candidate-set:v1:1:3:30:107:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=301]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=804]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=809]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=818]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=818]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=301]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:107:native:Lunar:43,29,55,68@3
- Strategic Planner [shadow_planning seq=311]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=822]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=826]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=830]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=311]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:30:107:native:Lunar:43,29,55,68@3, native-candidate-set:v1:1:3:32:115:native:Fumegante:43,35,19,10,12@4
- Strategic Planner [shadow_planning seq=321]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=837]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=840]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=846]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=321]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:32:115:native:Fumegante:43,35,19,10,12@4
- Strategic Planner [shadow_planning seq=331]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=849]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=852]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=331]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=332]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=7) · PPO actions: 2 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:32:115:native:Fumegante:43,35,19,10,12@4
- Strategic Planner [shadow_planning seq=342]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=861]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=873]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=867]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=870]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=342]: PASS → HOLD
- PPO observado [player_4_log.json seq=343]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 35 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 1 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:32:115:native:Fumegante:43,35,19,10,12@4, native-candidate-set:v1:1:3:35:128:native:Primordial:40,52,69,49@5
- Strategic Planner [shadow_planning seq=353]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=876]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=879]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=888]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=885]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=888]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=353]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 1 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:35:128:native:Primordial:40,52,69,49@5
- Strategic Planner [shadow_planning seq=363]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=891]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=363]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:35:128:native:Primordial:40,52,69,49@5
- Strategic Planner [shadow_planning seq=373]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=906]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=909]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=373]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=374]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 38 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 1 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:35:128:native:Primordial:40,52,69,49@5, native-candidate-set:v1:1:3:38:142:native:Lunar:43,68,55,29@6
- Strategic Planner [shadow_planning seq=384]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=918]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=921]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=930]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=924]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=927]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=930]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=384]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 39 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 1 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:38:142:native:Lunar:43,68,55,29@6
- Strategic Planner [shadow_planning seq=394]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=932]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=940]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=936]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=938]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=394]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 40 (same_player_round)
- Strategic reviews únicos: 3 (observações=5) · PPO actions: 1 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:38:142:native:Lunar:43,68,55,29@6, native-candidate-set:v1:1:3:40:152:native:Fumegante:43,35,19,10,12@7
- Strategic Planner [shadow_planning seq=404]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=942]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=944]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=404]: PASS → HOLD
- Outcome observado: placement=1 (correlação, não causalidade)

### Jogador 5 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=5]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=5]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=13]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=21]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=29]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=37]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=53]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=61]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=69]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=77]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=85]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=101]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=109]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=33]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=34]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=117]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=117]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=125]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=133]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=44]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=141]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=149]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=157]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=165]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=173]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=189]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=197]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=66]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=205]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=221]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=229]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=77]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=237]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=253]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=87]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=261]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=261]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=269]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=285]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=293]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=301]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=107]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=309]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=325]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=117]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=333]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=357]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=127]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=128]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=365]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=138]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=389]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=389]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=413]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=421]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=445]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=453]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=477]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=485]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=509]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=517]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=191]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=533]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=549]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=201]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=202]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=565]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=581]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=213]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=597]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=613]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=621]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=629]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=645]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=653]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=661]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=669]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=676]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=683]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=697]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=704]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=711]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=267]: MOVE_BOARD → MOVE
- Outcome observado: placement=7 (correlação, não causalidade)

### Jogador 6 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=6]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=6]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=14]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=22]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=30]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=38]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=54]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=62]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=70]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=78]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=86]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=102]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=110]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=33]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=34]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=118]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=118]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=126]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=134]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=44]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=142]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=150]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=158]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=166]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=174]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=190]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=198]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=66]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=206]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=222]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=230]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=77]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=238]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=254]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=87]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=262]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=262]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=270]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=286]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=294]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=302]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=107]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=310]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=326]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=117]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=334]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=358]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=127]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=128]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=366]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=366]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=138]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=390]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=390]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=414]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=422]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=446]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=454]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=478]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=486]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=510]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=518]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=191]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=534]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=550]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=201]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=202]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=566]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=582]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=213]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=598]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=614]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=622]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=630]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=646]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=654]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=662]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=670]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=677]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=684]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=698]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=705]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=712]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=726]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=732]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=267]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=738]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=750]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=277]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=278]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=762]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=762]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=768]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=774]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=288]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=289]: MOVE_BOARD → MOVE
- Outcome observado: placement=6 (correlação, não causalidade)

### Jogador 7 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=7]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=7]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=15]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=23]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=31]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=39]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=55]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=63]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=71]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=79]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=87]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=103]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=111]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=33]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=34]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=119]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=119]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=127]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=135]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=44]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=143]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=151]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=159]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=167]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=175]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=191]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=199]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=65]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=66]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=207]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=223]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=231]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=77]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=239]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=255]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=87]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=263]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=263]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=271]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=97]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=287]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=295]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=303]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=107]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=311]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=327]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=117]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=335]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=359]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=127]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=128]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=367]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=367]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=138]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=391]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=391]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=415]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=423]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=447]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=455]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=479]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=487]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=511]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=519]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=191]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=535]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=551]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=201]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=202]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=567]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=583]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=213]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=599]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=615]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=623]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=631]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=639]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=647]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=655]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=671]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=685]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=699]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=713]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=727]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=733]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=267]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=739]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=751]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=277]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=278]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=763]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=775]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=288]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=289]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=785]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=800]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=299]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=300]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=805]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=815]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=819]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=310]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=311]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=321]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=823]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=823]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_7_log.json seq=321]: MOVE_BOARD → MOVE
- PPO observado [player_7_log.json seq=322]: MOVE_BOARD → MOVE
- Outcome observado: placement=4 (correlação, não causalidade)

### Jogador 8 · round 1 (partial_or_unavailable)
- Strategic reviews únicos: 1 (observações=2) · PPO actions: 0 · Composition snapshots: 2 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [context_bridge seq=8]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=8]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=16]: baseline=NONE · contextual=BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 2 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=11]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=24]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=32]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=40]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=11]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=12]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=22]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=56]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=64]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=72]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=80]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=22]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=23]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=33]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=88]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=104]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=112]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=33]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=34]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=44]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=120]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=120]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=128]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=136]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=44]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=54]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=144]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=152]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=160]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=168]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=54]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=55]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=65]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=176]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=192]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=200]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=65]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=66]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=76]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=208]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=224]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=232]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=76]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=77]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=87]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=240]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=256]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=87]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=97]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=264]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=264]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=272]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=97]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=107]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=288]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=296]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=107]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=117]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=312]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=328]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=117]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=336]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=360]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=127]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=128]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=368]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=368]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=138]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=392]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=392]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=416]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=424]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=448]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=456]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=480]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=488]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=512]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=520]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=191]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=201]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=536]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=552]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=201]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=202]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=212]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=568]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=584]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=212]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=213]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=4) · PPO actions: 1 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=600]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=608]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=616]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=223]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=624]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=632]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=640]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=648]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=233]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=234]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=656]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=664]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=672]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=244]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=245]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=686]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=700]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=255]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=256]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=714]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=728]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=734]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=266]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=267]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=740]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=752]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=277]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=278]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=764]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=776]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=288]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=289]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=786]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=801]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=299]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=300]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=806]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=310]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=311]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=321]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=824]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=828]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=832]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=835]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=321]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=322]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 32 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=332]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=838]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=847]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=332]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=333]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=343]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=850]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=859]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=343]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=344]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=354]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=862]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=868]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=871]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=354]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=355]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=356]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=366]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=877]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=883]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=886]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=889]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=366]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=367]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=368]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 36 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=378]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=892]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=904]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=378]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=379]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=380]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=390]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=907]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=910]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=913]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=390]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=391]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 38 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=401]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=919]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=922]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=925]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=928]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=401]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=402]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=403]: MOVE_BOARD → MOVE
- Outcome observado: placement=3 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
