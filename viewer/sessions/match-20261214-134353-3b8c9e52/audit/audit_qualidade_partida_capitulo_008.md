<!-- source: audit_composition_intelligence.md; part: 1/3 -->
# Composition Intelligence — auditoria shadow

- Snapshots válidos: **1030**
- Revisões estratégicas únicas (jogador/round/versão/decisão/alvo): **1010**
- Recomendações registradas: **1030**
- Snapshots stale: **194**
- Snapshots disponíveis: **836**
- Snapshots não avaliados: **0**
- Schemas observados: **{'3': 1030}**
- Correlações posteriores: **233**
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
| HOLD | 273 | 1159 |
| KEEP | 560 | 1669 |
| REPLACE | 317 | 1313 |
| SEEK | 1110 | 3936 |
| UPGRADE | 20 | 30 |

