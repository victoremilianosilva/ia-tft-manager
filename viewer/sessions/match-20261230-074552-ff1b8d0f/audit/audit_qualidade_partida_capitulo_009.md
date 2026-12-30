<!-- source: audit_composition_intelligence.md; part: 1/3 -->
# Composition Intelligence — auditoria shadow

- Snapshots válidos: **1024**
- Revisões estratégicas únicas (jogador/round/versão/decisão/alvo): **950**
- Recomendações registradas: **1024**
- Snapshots stale: **126**
- Snapshots disponíveis: **898**
- Snapshots não avaliados: **0**
- Schemas observados: **{'3': 1024}**
- Correlações posteriores: **245**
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
| HOLD | 1727 | 1727 |
| KEEP | 831 | 831 |
| REPLACE | 4635 | 4635 |
| SEEK | 5162 | 5162 |
| UPGRADE | 4 | 4 |

## Cobertura das intenções por unidade

- champion_id: present=12359
- copies_by_star: present=12359
- copies_owned: present=12359
- highest_star: present=12359
- identity: identity_complete=12359
- intent: present=12359
- position: missing=12359, not_applicable=7840, unavailable=4519
- snapshot: available=12359
- target_star: present=12359

