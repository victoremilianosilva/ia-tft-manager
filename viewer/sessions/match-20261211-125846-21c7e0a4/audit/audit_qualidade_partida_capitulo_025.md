<!-- source: audit_sessao_integrado.md; part: 1/1 -->
# Índice integrado de auditoria

- Schema do índice: v2
- Match: 21c7e0a4-bc76-4c71-a49e-7cb56a3c3558
- Jogadores: 1, 2, 3, 4, 5, 6, 7, 8

## Encerramento da sessão

- Status: completed
- Motivo: engine_finished
- Último round/etapa: 37 / 6
- Último step concluído: 123
- Jogadores ainda vivos: 7

A partida foi concluída após confirmação do Engine.
- Grupos jogador/round: 237

## Integridade dos produtores

| Produtor | Registros | Disponível |
|---|---:|---|
| Strategic Planner | 983 | sim |
| Economic Controller | 724 | sim |
| Economy evidence records | 983 | sim |
| Economy evidence valid | 758 | sim |
| Board evidence records | 983 | sim |
| Board evidence valid | 758 | sim |
| Item evidence records | 983 | sim |
| Item evidence valid | 758 | sim |
| Unit Priority | 983 | sim |
| Lineup Planner | 983 | sim |
| Composition Intelligence | 983 | sim |
| Action Evaluator baseline | 724 | sim |
| Contextual Action Evaluator | 724 | sim |
| Ações PPO observadas | 516 | sim |
| Outcomes | 237 | sim |

## Integridade do stream

- Envelopes de composição incompletos: 0
- Divergências de identidade no Context Bridge: 0
- Sequências duplicadas: 0
- Inversões de sequência: 0
- Lacunas de sequência: 0
- Eventos duplicados no log de jogadores: 0
- Conflitos de sequência no log de jogadores: 0
- Conflitos de sequência Composition Intelligence: 0
- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): 758
- Divergências baseline × contextual nesses snapshots: 13
- Registros sem versão (legado): 0
- Schemas incompatíveis: 0
- Erros de parsing: 0

## Comparação PPO × Evaluator por identidade exata

- Contextos de decisão: 732.
- Pares contexto/ação com identidade exata: 506.
- Pares exatos com Evaluator disponível: 506.
- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.
- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.

| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 378 | 74 | 304 | 354 |
| Contextual | 491 | 113 | 378 | 241 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

## Comparação temporal de snapshots — trilha separada

- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.
| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |
|---|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 516 |
| Contextual | 0 | 0 | 0 | 516 |

### Comparação com taxonomia semântica normalizada

- Versão da taxonomia: v1
| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |
|---|---:|---:|---:|---:|
| Baseline | 0 | 74 | 304 | 354 |
| Contextual | 41 | 72 | 378 | 241 |
| Shadow (mesma decisão) | 0 | 0 | 0 | 0 |

#### Exemplos — Baseline

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| MOVE_BENCH | DEPLOY_OR_MOVE | 5 | DEPLOY_OR_MOVE | partial_compatibility |
| SELL | SELL_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |
| BUY | BUY_UNIT | 5 | DEPLOY_OR_MOVE | incompatible |

#### Exemplos — Contextual

| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |
|---|---|---|---|---|
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| BUY | BUY_UNIT | 1 | BUY_UNIT | direct_match |
| MOVE_BOARD | DEPLOY_OR_MOVE | 1 | BUY_UNIT | incompatible |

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
- Evaluators [composition_diagnostics.jsonl seq=41]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=49]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=57]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=14]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=65]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=73]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=81]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=89]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=24]: MOVE_BENCH → MOVE
- PPO observado [player_1_log.json seq=25]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=97]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=105]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=113]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=121]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=129]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=137]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=145]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=153]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=47]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=161]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=169]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=177]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=185]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=58]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=69]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=193]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=201]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=209]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=217]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=69]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=70]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=80]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=225]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=233]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=241]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=249]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=80]: BUY → BUY_UNIT
- PPO observado [player_1_log.json seq=81]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=92]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=257]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=265]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=273]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=281]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=92]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=93]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=289]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=297]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=305]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=313]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=103]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=104]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=321]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=329]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=337]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=345]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=114]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=115]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=353]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=361]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=369]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=377]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=125]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=126]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=385]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=393]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=401]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=409]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=136]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=137]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=417]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=425]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=433]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=441]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=147]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=148]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=449]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=457]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=465]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=473]: baseline=NONE · contextual=HOLD
- PPO observado [player_1_log.json seq=158]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=159]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=481]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=489]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=497]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=505]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=169]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=170]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=513]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=521]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=529]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=537]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=180]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=545]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=553]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=561]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=569]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=191]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=192]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=577]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=585]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=593]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=601]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=202]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=203]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=213]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=608]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=622]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=629]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=636]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=213]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=214]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=215]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=225]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=643]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=650]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=657]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=664]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=225]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=226]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=236]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=671]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=678]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=685]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=692]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=236]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=237]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=247]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=699]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=706]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=713]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=720]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=247]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=248]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=258]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=726]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=732]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=738]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=744]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=258]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=259]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=750]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=756]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=762]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=768]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=269]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=270]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=774]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=780]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=786]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=792]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=280]: MOVE_BOARD → MOVE
- PPO observado [player_1_log.json seq=281]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 1 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=798]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=798]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=804]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=810]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_1_log.json seq=291]: BUY_XP → BUY_XP
- PPO observado [player_1_log.json seq=292]: BUY_XP → BUY_XP
- Outcome observado: placement=6 (correlação, não causalidade)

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
- PPO observado [player_2_log.json seq=14]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=66]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=74]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=82]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=90]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_2_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=25]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=98]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=106]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=106]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=114]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=122]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=130]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=138]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=146]: baseline=HOLD · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=154]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=48]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=58]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=162]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=186]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=170]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=178]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=186]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=60]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=70]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=194]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=202]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=210]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=218]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=70]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=72]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=82]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=226]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=234]: baseline=MOVE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=242]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=250]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=82]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=83]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=93]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=258]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=266]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=274]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=282]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=93]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=94]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=104]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=290]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=298]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=306]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=314]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=104]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=105]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=115]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=322]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=330]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=338]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=346]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=115]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=117]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=354]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=362]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=370]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=378]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=127]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=128]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=138]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=386]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=394]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=402]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=410]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=138]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=139]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=149]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=418]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=426]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=434]: baseline=HOLD · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=442]: baseline=HOLD · contextual=HOLD
- PPO observado [player_2_log.json seq=149]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=150]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=160]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=450]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=458]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=466]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=474]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=160]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=161]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=171]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=482]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=506]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=490]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=498]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=506]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=171]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=172]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 17 (same_player_round)
- Strategic reviews únicos: 4 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2, native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=182]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=514]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=522]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=538]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=522]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=530]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=538]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=182]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=183]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=546]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=554]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=562]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=570]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=193]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=194]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=578]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=586]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=594]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=602]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=204]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=205]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=609]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=623]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=630]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=637]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=215]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=216]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=217]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=644]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=651]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=658]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=665]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=227]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=228]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=672]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=679]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=686]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=693]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=238]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=239]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=700]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=707]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=714]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=721]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=249]: MOVE_BOARD → MOVE
- PPO observado [player_2_log.json seq=250]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=260]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=727]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=733]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=739]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=745]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=260]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=261]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=271]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=751]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=757]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=763]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=769]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=271]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=272]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 26 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=282]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=775]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=793]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=781]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=787]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=793]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=282]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=283]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=293]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=799]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=816]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=805]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=811]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=816]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=293]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=294]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=304]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=821]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=831]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=836]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=841]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=304]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=305]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=306]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=316]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=845]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=861]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=853]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=857]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=861]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=316]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=317]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=318]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=328]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=865]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=881]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=873]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=877]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=881]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=328]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=329]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=330]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=340]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=885]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=893]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=897]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=901]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=340]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=341]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=342]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=352]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=904]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=916]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=910]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=913]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=916]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=352]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=353]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=354]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 33 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=364]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=919]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=931]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=925]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=928]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=931]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=364]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_2_log.json seq=365]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=366]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=376]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=934]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=940]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=943]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=946]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=376]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=377]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=378]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 2 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:1:17:66:native:Primordial:40,52,69,49@2
- Strategic Planner [shadow_planning seq=388]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=949]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=952]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=955]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=958]: baseline=MOVE · contextual=MOVE
- PPO observado [player_2_log.json seq=388]: BUY_XP → BUY_XP
- PPO observado [player_2_log.json seq=389]: BUY → BUY_UNIT
- PPO observado [player_2_log.json seq=390]: BUY → BUY_UNIT
- Outcome observado: placement=3 (correlação, não causalidade)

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
- Evaluators [composition_diagnostics.jsonl seq=43]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=51]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=59]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_3_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=14]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=67]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=75]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=83]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=91]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=25]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=99]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=107]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=115]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=123]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=47]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=131]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=139]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=147]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=155]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=47]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=48]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=58]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=163]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=171]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=179]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=187]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_3_log.json seq=60]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=70]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=195]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=203]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=211]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=219]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=70]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=71]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=81]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=227]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=235]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=243]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=251]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=81]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=82]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=92]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=259]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=267]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=275]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=283]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=92]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=93]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=104]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=291]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=299]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=307]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=315]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=104]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=105]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=115]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=323]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=331]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=339]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=347]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=115]: MOVE_BOARD → MOVE
- PPO observado [player_3_log.json seq=116]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=126]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=355]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=363]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=371]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=379]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=126]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=127]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=137]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=387]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=395]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=403]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=411]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=137]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=138]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=148]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=419]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=427]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=435]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=443]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=148]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=149]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=159]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=451]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=459]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=467]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=475]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=159]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=160]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=483]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=491]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=499]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=507]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=170]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=171]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=515]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=523]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=531]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=539]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=181]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=182]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=193]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=547]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=555]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=563]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=571]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=193]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=194]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=204]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=579]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=587]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=595]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=603]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=204]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=205]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=215]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=610]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=624]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=631]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=638]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=215]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=216]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=217]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=227]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=645]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=652]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=659]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=666]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=227]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=228]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=238]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=673]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=680]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=687]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=694]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=238]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=239]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 3 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1
- Strategic Planner [shadow_planning seq=249]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=701]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=701]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=708]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=715]: baseline=MOVE · contextual=MOVE
- PPO observado [player_3_log.json seq=249]: BUY_XP → BUY_XP
- PPO observado [player_3_log.json seq=250]: BUY → BUY_UNIT
- Outcome observado: placement=7 (correlação, não causalidade)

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
- Evaluators [composition_diagnostics.jsonl seq=44]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=52]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=60]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=14]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=68]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=76]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=84]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=92]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_4_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=25]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=100]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=108]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=108]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=116]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=124]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=132]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=140]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=148]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=156]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=47]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=58]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=164]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=172]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=180]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=188]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=58]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=60]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=72]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=196]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=204]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=212]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=220]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=72]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=73]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 8 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=83]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=228]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=252]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=236]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=244]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=252]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=83]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=84]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=94]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=260]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=268]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=276]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=284]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=94]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=95]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 10 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=105]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=292]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=316]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=300]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=308]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=316]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=105]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=106]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=116]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=324]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=348]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=332]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=340]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=348]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=116]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=117]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=127]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=356]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=364]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=372]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=380]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=127]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=128]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=140]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=388]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=412]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=396]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=404]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=412]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=140]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=141]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 14 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=152]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=420]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=444]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=428]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=436]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=444]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=152]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=153]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=163]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=452]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=460]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=468]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=476]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=163]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=164]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=174]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=484]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=492]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=500]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=508]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=174]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=175]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=186]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=516]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=524]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=532]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=540]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=186]: BUY → BUY_UNIT
- PPO observado [player_4_log.json seq=188]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 18 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=198]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=548]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=572]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=556]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=564]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=572]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=198]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=199]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=210]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=580]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=588]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=596]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=604]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=210]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=211]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=221]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=611]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=639]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=625]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=632]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=639]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=221]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=222]: MOVE_BOARD → MOVE
- PPO observado [player_4_log.json seq=223]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=233]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=646]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=653]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=660]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=667]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=233]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=234]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=244]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=674]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=681]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=688]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=695]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=244]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=245]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=255]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=702]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=709]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=716]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=722]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=255]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=256]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=266]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=728]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=746]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=734]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=740]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=746]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=266]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=267]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=277]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=752]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=770]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=758]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=764]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=770]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=277]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=278]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=288]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=776]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=782]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=788]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=794]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=288]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=289]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 27 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=299]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=800]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=817]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=806]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=812]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=817]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=299]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=300]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 4 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1
- Strategic Planner [shadow_planning seq=310]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=822]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=827]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=832]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=837]: baseline=MOVE · contextual=MOVE
- PPO observado [player_4_log.json seq=310]: BUY_XP → BUY_XP
- PPO observado [player_4_log.json seq=311]: SELL → SELL
- PPO observado [player_4_log.json seq=312]: BUY_XP → BUY_XP
- Outcome observado: placement=5 (correlação, não causalidade)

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
- Evaluators [composition_diagnostics.jsonl seq=45]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=53]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=61]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_5_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=13]: MOVE_BENCH → MOVE
- PPO observado [player_5_log.json seq=14]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=69]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=77]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=85]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=93]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=25]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=101]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=109]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=117]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=125]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=133]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=141]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=149]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=157]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=47]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=165]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=173]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=181]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=189]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=57]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=58]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=197]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=205]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=213]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=221]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=68]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=69]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=229]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=237]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=245]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=253]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=79]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=80]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=261]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=269]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=277]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=285]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=90]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=91]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=293]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=301]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=309]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=317]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=101]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=102]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=325]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=333]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=341]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=349]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=112]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=114]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=124]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=357]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=365]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=373]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=381]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=124]: BUY → BUY_UNIT
- PPO observado [player_5_log.json seq=126]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=389]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=397]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=405]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=413]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=136]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=137]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=421]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=429]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=437]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=445]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=147]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=453]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=477]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=461]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=469]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=477]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=485]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=509]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=493]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=501]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=509]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=169]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=170]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=517]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=525]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=533]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=541]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=549]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=557]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=565]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=573]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=191]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=192]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 5 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=5) · PPO actions: 2 · Composition snapshots: 3 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=581]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=581]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=589]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=597]: baseline=MOVE · contextual=MOVE
- PPO observado [player_5_log.json seq=202]: MOVE_BOARD → MOVE
- PPO observado [player_5_log.json seq=203]: MOVE_BOARD → MOVE
- Outcome observado: placement=8 (correlação, não causalidade)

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
- Evaluators [composition_diagnostics.jsonl seq=46]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=54]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=62]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_6_log.json seq=12]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=13]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=14]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=70]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=78]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=86]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=94]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=25]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=102]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=110]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=118]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=126]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=134]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=142]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=150]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=158]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=46]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=47]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=166]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=174]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=182]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=190]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=59]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=69]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=198]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=206]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=214]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=222]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=69]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=71]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=81]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=230]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=238]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=246]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=254]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=81]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=82]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=92]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=262]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=270]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=278]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=286]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=92]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=93]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=294]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=302]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=310]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=318]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=103]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=104]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=326]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=334]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=342]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=350]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=114]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=115]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=358]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=366]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=374]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=382]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=125]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=126]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=390]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=398]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=406]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=414]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=136]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=137]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=422]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=430]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=438]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=446]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=147]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=148]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=454]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=462]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=470]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=478]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=158]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=159]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=169]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=486]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=494]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=502]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=510]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=169]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=170]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=180]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=518]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=526]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=534]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=542]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=180]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=181]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=191]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=550]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=558]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=566]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=574]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=191]: BUY → BUY_UNIT
- PPO observado [player_6_log.json seq=192]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=202]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=582]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=590]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=598]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=605]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=202]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=203]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 20 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=213]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=612]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=626]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=633]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=640]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=213]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=214]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=215]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=225]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=647]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=654]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=661]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=668]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=225]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=226]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=236]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=675]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=682]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=689]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=696]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=236]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=237]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=247]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=703]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=710]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=717]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=723]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=247]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=248]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=258]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=729]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=747]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=735]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=741]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=747]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=258]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=259]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=753]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=771]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=759]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=765]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=771]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=269]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=270]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=777]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=783]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=789]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=795]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=280]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=281]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=801]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=807]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=813]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=818]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=291]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=292]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=302]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=823]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=833]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=838]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=842]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=302]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=303]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=304]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=846]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=854]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=858]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=862]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=314]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=315]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=316]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=326]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=866]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=874]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=878]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=882]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=326]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=327]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=328]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 31 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=886]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=902]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=894]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=898]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=902]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=338]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=339]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=340]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=350]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=905]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=917]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=911]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=914]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=917]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=350]: MOVE_BOARD → MOVE
- PPO observado [player_6_log.json seq=351]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=352]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=362]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=920]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=926]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=929]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=932]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=362]: EQUIP_FROM_INVENTORY → unavailable
- PPO observado [player_6_log.json seq=363]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=364]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 34 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=374]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=935]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=941]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=944]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=947]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=374]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=375]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=376]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 35 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=386]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=950]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=956]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=959]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=961]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=386]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=387]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=388]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 36 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=398]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=963]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=971]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=967]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=969]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=971]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=398]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=399]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=400]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 6 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=9) · PPO actions: 4 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:5:3:9:native:Emanador:2,24,33,44,48@1
- Strategic Planner [shadow_planning seq=410]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=973]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=977]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=979]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=981]: baseline=MOVE · contextual=MOVE
- PPO observado [player_6_log.json seq=410]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=411]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=412]: BUY_XP → BUY_XP
- PPO observado [player_6_log.json seq=413]: BUY_XP → BUY_XP
- Outcome observado: placement=2 (correlação, não causalidade)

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
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=12]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=31]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=39]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=47]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=55]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=63]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=14]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 3 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=71]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=79]: PIVOT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=79]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=87]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=95]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=25]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 4 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=103]: PIVOT (reason unavailable)
- Strategic Planner [context_bridge seq=127]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=111]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=119]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=127]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=35]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=36]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=47]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=135]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=143]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=151]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=159]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=47]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=48]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 6 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=58]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=167]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=175]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=175]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=183]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=191]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=58]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=59]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=70]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=199]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=207]: baseline=MOVE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=215]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=223]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=70]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=71]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=81]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=231]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=239]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=247]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=255]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=81]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=82]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=92]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=263]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=271]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=279]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=287]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=92]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=93]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=103]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=295]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=303]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=311]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=319]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=103]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=104]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 11 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=114]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=327]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=351]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=335]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=343]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=351]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=114]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=115]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=125]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=359]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=367]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=375]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=383]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=125]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=126]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 13 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=136]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=391]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=399]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=399]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=407]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=415]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=136]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=137]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=147]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=423]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=431]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=439]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=447]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=147]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=148]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 15 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=158]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=455]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=479]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=463]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=471]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=479]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=158]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=159]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 16 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=170]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=487]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=495]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=503]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=511]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=170]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=171]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 17 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=181]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=519]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=527]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=535]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=543]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=181]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=182]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=192]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=551]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=559]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=567]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=575]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=192]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=193]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=203]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=583]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=591]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=599]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=606]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=203]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=204]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=214]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=613]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=641]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=627]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=634]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=641]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=214]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=215]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=216]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=226]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=648]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=655]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=662]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=669]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=226]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=227]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 22 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=237]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=676]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=683]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=690]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=697]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=237]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=238]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 23 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=248]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=704]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=724]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=711]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=718]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=724]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=248]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=249]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 24 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=259]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=730]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=748]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=736]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=742]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=748]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=259]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=260]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 25 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=270]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=754]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=772]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=760]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=766]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=772]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=270]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=271]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=281]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=778]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=784]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=790]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=796]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=281]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=282]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=292]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=802]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=808]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=814]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=819]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=292]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=293]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 28 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=303]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=824]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=843]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=834]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=839]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=843]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=303]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=304]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=305]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 29 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=315]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=847]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=863]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=855]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=859]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=863]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=315]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=316]: CRAFT_AND_EQUIP → unavailable
- PPO observado [player_7_log.json seq=317]: CRAFT_AND_EQUIP → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 30 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=327]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=867]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=875]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=879]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=883]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=327]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=328]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=329]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 31 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=339]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=887]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=903]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=895]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=899]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=903]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=339]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=340]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=341]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 32 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=351]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=906]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=912]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=912]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=915]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=918]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=351]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=352]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=353]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 33 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=363]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=921]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=927]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=930]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=933]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=363]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=364]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=365]: EQUIP_FROM_INVENTORY → unavailable
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 34 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=375]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=936]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=948]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=942]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=945]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=948]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=375]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=376]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=377]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 35 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=387]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=951]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=962]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=957]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=960]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=962]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=387]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=388]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=389]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 36 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=400]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=964]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=972]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=968]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=970]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=972]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=400]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=401]: BUY_XP → BUY_XP
- PPO observado [player_7_log.json seq=402]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 7 · round 37 (same_player_round)
- Strategic reviews únicos: 2 (observações=10) · PPO actions: 4 · Composition snapshots: 6 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:6:2:5:native:Lutador:8,4,59,34,14,51@1
- Strategic Planner [shadow_planning seq=413]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=974]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=980]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=982]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=983]: baseline=MOVE · contextual=MOVE
- PPO observado [player_7_log.json seq=413]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=415]: SELL → SELL
- PPO observado [player_7_log.json seq=417]: BUY → BUY_UNIT
- PPO observado [player_7_log.json seq=418]: SELL → SELL
- Outcome observado: placement=1 (correlação, não causalidade)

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
- Evaluators [composition_diagnostics.jsonl seq=48]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=56]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=64]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=12]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=13]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=14]: MOVE_BENCH → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 3 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=24]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=72]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=80]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=88]: baseline=NONE · contextual=HOLD
- Evaluators [composition_diagnostics.jsonl seq=96]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=24]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=25]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 4 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=35]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=104]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=112]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=120]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=128]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=35]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=36]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 5 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=46]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=136]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=144]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=152]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=160]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=46]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=47]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 6 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=57]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=168]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=176]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=184]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=192]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=57]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=58]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 7 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=68]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=200]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=208]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=216]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=224]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=68]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=69]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 8 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=79]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=232]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=240]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=248]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=256]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=79]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=80]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 9 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=90]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=264]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=272]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=280]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=288]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=90]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=91]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 10 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=101]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=296]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=304]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=312]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=320]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=101]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=102]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 11 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=112]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=328]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=336]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=344]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=352]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=112]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=113]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 12 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=123]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=360]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=368]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=376]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=384]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=123]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=124]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 13 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=134]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=392]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=400]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=408]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=416]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=134]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=135]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 14 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=145]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=424]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=432]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=440]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=448]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=145]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=146]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 15 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0
- Strategic Planner [shadow_planning seq=156]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=456]: INITIAL_SELECTION (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=464]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=472]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=480]: baseline=NONE · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=156]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=157]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 16 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: unavailable@0, native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=167]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=488]: INITIAL_SELECTION (reason unavailable)
- Strategic Planner [context_bridge seq=512]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=496]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=504]: baseline=NONE · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=512]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=167]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=168]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 17 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=178]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=520]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=544]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=528]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=536]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=544]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=178]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=179]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 18 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=189]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=552]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=560]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=568]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=576]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=189]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=190]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 19 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=200]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=584]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=592]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=600]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=607]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=200]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=201]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 20 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=211]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=614]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=628]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=628]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=635]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=642]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=211]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=212]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=213]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 21 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=223]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=649]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=656]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=663]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=670]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=223]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=224]: SELL → SELL
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 22 (same_player_round)
- Strategic reviews únicos: 3 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=234]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=677]: ADAPT (reason unavailable)
- Strategic Planner [context_bridge seq=684]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=684]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=691]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=698]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=234]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=235]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 23 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=245]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=705]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=712]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=719]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=725]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=245]: BUY → BUY_UNIT
- PPO observado [player_8_log.json seq=246]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 24 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=257]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=731]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=737]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=743]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=749]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=257]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=258]: BUY → BUY_UNIT
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 25 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=269]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=755]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=761]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=767]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=773]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=269]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=270]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 26 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=280]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=779]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=785]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=791]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=797]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=280]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=281]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 27 (same_player_round)
- Strategic reviews únicos: 2 (observações=6) · PPO actions: 2 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=291]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=803]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=809]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=815]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=820]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=291]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=292]: MOVE_BOARD → MOVE
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 28 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=302]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=825]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=835]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=840]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=844]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=302]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=303]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=304]: PASS → HOLD
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 29 (same_player_round)
- Strategic reviews únicos: 2 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=314]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=848]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=856]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=860]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=864]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=314]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=315]: MOVE_BOARD → MOVE
- PPO observado [player_8_log.json seq=316]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 30 (same_player_round)
- Strategic reviews únicos: 3 (observações=8) · PPO actions: 3 · Composition snapshots: 5 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=326]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=868]: KEEP (reason unavailable)
- Strategic Planner [context_bridge seq=876]: ADAPT (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=876]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=880]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=884]: baseline=MOVE · contextual=MOVE
- PPO observado [player_8_log.json seq=326]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=327]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=328]: BUY_XP → BUY_XP
- Outcome observado: placement=None (correlação, não causalidade)

### Jogador 8 · round 31 (same_player_round)
- Strategic reviews únicos: 2 (observações=7) · PPO actions: 3 · Composition snapshots: 4 · Outcomes: 1
- Composition identity/version: native-candidate-set:v1:1:7:16:64:native:Enfeitiçador:28,3,20,41,11,30,55@1
- Strategic Planner [shadow_planning seq=338]: unavailable (reason unavailable)
- Strategic Planner [context_bridge seq=888]: KEEP (reason unavailable)
- Evaluators [composition_diagnostics.jsonl seq=892]: baseline=MOVE · contextual=MOVE
- Evaluators [composition_diagnostics.jsonl seq=896]: baseline=BUY_UNIT · contextual=BUY_UNIT
- Evaluators [composition_diagnostics.jsonl seq=900]: baseline=BUY_UNIT · contextual=BUY_UNIT
- PPO observado [player_8_log.json seq=338]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=339]: BUY_XP → BUY_XP
- PPO observado [player_8_log.json seq=340]: MOVE_BENCH → MOVE
- Outcome observado: placement=4 (correlação, não causalidade)

## Limitações explícitas

- Associação por match/player/round não demonstra causalidade.
- Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.
- Ação PPO não é ground truth; concordância não é métrica de qualidade.
- Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.
- Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.
- Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.
- Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.
