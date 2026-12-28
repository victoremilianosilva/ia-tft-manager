<!-- source: audit_composition_intelligence.md; part: 1/3 -->
# Composition Intelligence — auditoria shadow

- Snapshots válidos: **1000**
- Revisões estratégicas únicas (jogador/round/versão/decisão/alvo): **988**
- Recomendações registradas: **1000**
- Snapshots stale: **162**
- Snapshots disponíveis: **838**
- Snapshots não avaliados: **0**
- Schemas observados: **{'3': 1000}**
- Correlações posteriores: **240**
- Escopo da validação de sequência: **per_player**
- Duplicações por jogador (player_sequence): **nenhuma**
- Inversões por jogador (player_sequence): **0**
- Duplicações no contador global: **nenhuma**
- Inversões no stream global: **7**
- Regressões de versão por jogador: **0**

## Intenções por unidade — decisões únicas

As contagens abaixo deduplicam observações repetidas da mesma unidade dentro da mesma revisão estratégica. A contagem de snapshots permanece disponível para comparação.

| Intenção | Decisões únicas | Observações nos snapshots |
|---|---:|---:|
| HOLD | 1490 | 1490 |
| KEEP | 822 | 822 |
| REPLACE | 4319 | 4319 |
| SEEK | 4793 | 4793 |
| UPGRADE | 4 | 4 |

## Cobertura das intenções por unidade

- champion_id: present=11428
- copies_by_star: present=11428
- copies_owned: present=11428
- highest_star: present=11428
- identity: identity_complete=11428
- intent: present=11428
- position: missing=11428, not_applicable=7309, unavailable=4119
- snapshot: available=11428
- target_star: present=11428

