<!-- source: audit_composition_intelligence.md; part: 1/1 -->
# Composition Intelligence — auditoria shadow

- Snapshots válidos: **1157**
- Revisões estratégicas únicas (jogador/round/versão/decisão/alvo): **1090**
- Recomendações registradas: **1157**
- Snapshots stale: **859**
- Correlações posteriores: **244**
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
| HOLD | 234 | 804 |
| KEEP | 95 | 328 |
| REPLACE | 436 | 1840 |
| SEEK | 305 | 1072 |

## Detalhamento das intenções

| Jogador | Round | Versão | Unidade (ID) | Intenção | Relação | Prioridade | Confiança* | Cópias | Alvo estrelas | Evidências / justificativas | Snapshots |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---|---:|
| Jogador 3 | 10 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 10 | 1 | 0 | KEEP | ACTIVE_FLEX | 206 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 10 | 1 | 0 | KEEP | SHARED_FLEX | 206 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 10 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 10 | 1 | 1 | SEEK | MISSING_TARGET | 304 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 10 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 10 | 1 | 21 | KEEP | ACTIVE_FLEX | 205 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 10 | 1 | 21 | KEEP | SHARED_FLEX | 205 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 10 | 1 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 10 | 1 | 25 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 10 | 1 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 29 | KEEP | ACTIVE_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 10 | 1 | 29 | KEEP | SHARED_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 10 | 1 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 38 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 10 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 11 | 1 | 0 | KEEP | SHARED_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 11 | 2 | 0 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 11 | 2 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 11 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 11 | 2 | 2 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 11 | 2 | 15 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 1 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 11 | 2 | 18 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 1 | 21 | KEEP | SHARED_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 11 | 2 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 11 | 1 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 29 | KEEP | SHARED_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 11 | 2 | 29 | KEEP | SHARED_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 11 | 2 | 29 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 11 | 1 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 1 | 38 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 11 | 2 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 11 | 2 | 43 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 3 | 11 | 1 | 50 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 11 | 2 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 11 | 2 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 12 | 2 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 2 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 12 | 2 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 12 | 2 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 15 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 12 | 2 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 12 | 2 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 18 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 12 | 2 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 12 | 2 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 12 | 2 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 12 | 2 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 29 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 12 | 2 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 12 | 2 | 43 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 12 | 2 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 12 | 2 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 13 | 2 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 29 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 13 | 2 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 13 | 2 | 43 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 13 | 2 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 13 | 2 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 14 | 2 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 29 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 14 | 2 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 14 | 2 | 43 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 14 | 2 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 14 | 2 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 15 | 2 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 29 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 15 | 2 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 15 | 2 | 43 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 15 | 2 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 15 | 2 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 16 | 2 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 3 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 16 | 2 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 22 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 16 | 2 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 26 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 16 | 2 | 29 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 16 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 16 | 2 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 16 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 16 | 2 | 43 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 3 | 16 | 3 | 49 | SEEK | MISSING_TARGET | 307 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 16 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 16 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 3 | 16 | 3 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 3 | 16 | 2 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 16 | 2 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 16 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 17 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 17 | 3 | 2 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 17 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 17 | 3 | 15 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 17 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 17 | 3 | 18 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 17 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 17 | 3 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 17 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 17 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 17 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 17 | 3 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 17 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 18 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 2 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 18 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 18 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 15 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 18 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 18 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 18 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 18 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 18 | 3 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 18 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 18 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 18 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 18 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 18 | 3 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 18 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 19 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 19 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 19 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 19 | 3 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 19 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 20 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 20 | 3 | 2 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 20 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 20 | 3 | 15 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 20 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 20 | 3 | 18 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 20 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 20 | 3 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 20 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 20 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 20 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 20 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 20 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 21 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 2 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 21 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 21 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 15 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 21 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 21 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 18 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 21 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 21 | 3 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 21 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 21 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 21 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 21 | 3 | 38 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 21 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 21 | 3 | 40 | KEEP | SHARED_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 21 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 21 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 21 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 22 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 22 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 22 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 22 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 3 | 22 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 3 | 22 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 23 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 23 | 3 | 0 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 23 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 23 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 23 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 23 | 3 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 23 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 23 | 3 | 29 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 23 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 23 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 23 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 23 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 23 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 23 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 23 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 23 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 23 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 24 | 3 | 0 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 24 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 24 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 24 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 24 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 21 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 24 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 24 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 29 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 24 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 24 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 24 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 24 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 24 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 24 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 24 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 24 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 24 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 24 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 25 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 25 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 25 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 25 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 25 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 26 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 26 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 26 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 26 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 26 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 26 | 3 | 37 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 26 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 26 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 26 | 3 | 38 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 26 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 26 | 3 | 40 | KEEP | SHARED_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 26 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 26 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 26 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 27 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 27 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 27 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 27 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 27 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 27 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 27 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 27 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 27 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 27 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 27 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 28 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 28 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 28 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 28 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 28 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 28 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 28 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 28 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 28 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 28 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 28 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 29 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 29 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 29 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 29 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 29 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 3 | 1 | 0 | KEEP | ACTIVE_FLEX | 206 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 3 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 3 | 1 | 1 | SEEK | MISSING_TARGET | 304 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 3 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 3 | 1 | 1 | SEEK | MISSING_TARGET | 209 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 3 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 3 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 3 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 3 | 1 | 25 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 3 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 3 | 1 | 29 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 3 | 1 | 29 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 3 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 3 | 1 | 50 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 30 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 30 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 30 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 30 | 3 | 30 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 30 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 30 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 30 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 30 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 30 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 30 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 3 | 30 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 31 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 31 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 31 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 31 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 31 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 31 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 31 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 3 | 31 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 31 | 3 | 38 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 31 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 31 | 3 | 40 | KEEP | SHARED_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 31 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 31 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 31 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 32 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 32 | 3 | 38 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 32 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 32 | 3 | 40 | KEEP | SHARED_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 32 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 32 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 32 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 32 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 33 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 33 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 33 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 33 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 33 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 33 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 33 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 33 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 33 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 33 | 3 | 38 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 33 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 33 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 33 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 33 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 33 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 34 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 39 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 34 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 34 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 34 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 34 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 35 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 39 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 35 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 6 |
| Jogador 3 | 35 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 35 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 6 |
| Jogador 3 | 35 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 36 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 36 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 36 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 16 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 36 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 36 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 36 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 36 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 36 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 36 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 36 | 3 | 39 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 36 | 3 | 39 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 36 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 6 |
| Jogador 3 | 36 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 36 | 3 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 6 |
| Jogador 3 | 36 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 37 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 6 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 37 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 37 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 37 | 3 | 16 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 37 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 30 | HOLD | BRIDGE | 150 | 0.0 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 37 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 37 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 37 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 37 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 37 | 3 | 39 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 37 | 3 | 39 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 37 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 6 |
| Jogador 3 | 37 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 37 | 3 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 6 |
| Jogador 3 | 37 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 38 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 16 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 39 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 38 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 6 |
| Jogador 3 | 38 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 38 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 6 |
| Jogador 3 | 38 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 39 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 16 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 39 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 39 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 39 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 39 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 39 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 39 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 39 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 3 | 39 | 3 | 58 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 39 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 4 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 4 | 1 | 1 | SEEK | MISSING_TARGET | 209 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 4 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 4 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 4 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 4 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 4 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 4 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 4 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 4 | 1 | 29 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 4 | 1 | 50 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 40 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 39 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 6 |
| Jogador 3 | 40 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 40 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 6 |
| Jogador 3 | 40 | 3 | 58 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 40 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 41 | 3 | 0 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 16 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 18 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 21 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 29 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 30 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 37 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 38 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 39 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 40 | KEEP | ACTIVE_FLEX | 204 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 6 |
| Jogador 3 | 41 | 3 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 41 | 3 | 52 | SEEK | MISSING_TARGET | 518 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 6 |
| Jogador 3 | 41 | 3 | 58 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 6 |
| Jogador 3 | 41 | 3 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 6 |
| Jogador 3 | 5 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 5 | 1 | 0 | KEEP | SHARED_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 5 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 5 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 5 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 5 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 5 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 5 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 5 | 1 | 21 | KEEP | SHARED_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 3 | 5 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 5 | 1 | 29 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 5 | 1 | 29 | SEEK | MISSING_TARGET | 208 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 5 | 1 | 50 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 3 | 5 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 3 | 6 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 6 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 6 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 6 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 6 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 6 | 1 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 6 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 6 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 6 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 6 | 1 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 6 | 1 | 29 | KEEP | ACTIVE_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 6 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 7 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 7 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 7 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 7 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 7 | 1 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 7 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 7 | 1 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 29 | KEEP | ACTIVE_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 3 | 7 | 1 | 37 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 7 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 8 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 8 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 8 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 8 | 1 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 8 | 1 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 29 | KEEP | ACTIVE_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 3 | 8 | 1 | 37 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 3 | 8 | 1 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 3 | 8 | 1 | 38 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 3 | 8 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 3 | 9 | 1 | 0 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 9 | 1 | 0 | KEEP | SHARED_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 9 | 1 | 1 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 9 | 1 | 2 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 3 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 6 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 15 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 16 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 18 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 21 | KEEP | ACTIVE_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 9 | 1 | 21 | KEEP | SHARED_FLEX | 305 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 9 | 1 | 22 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 25 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 3 | 9 | 1 | 26 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 29 | KEEP | ACTIVE_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 2 |
| Jogador 3 | 9 | 1 | 29 | KEEP | SHARED_FLEX | 203 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 3 | 9 | 1 | 37 | HOLD | OUTSIDE_TARGET | 10 | 0.0 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 38 | REPLACE | OUTSIDE_TARGET | 0 | 0.0 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 3 | 9 | 1 | 50 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 3 | 9 | 1 | 50 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 11 | 1 | 7 | KEEP | ACTIVE_FLEX | 207 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 1 |
| Jogador 8 | 11 | 1 | 7 | KEEP | ACTIVE_FLEX | 307 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 3 |
| Jogador 8 | 11 | 1 | 13 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 11 | 1 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 11 | 1 | 15 | SEEK | MISSING_TARGET | 304 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 11 | 1 | 15 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 11 | 1 | 15 | SEEK | MISSING_TARGET | 209 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 11 | 1 | 22 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 11 | 1 | 22 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 11 | 1 | 40 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 8 | 11 | 1 | 42 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 11 | 1 | 42 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 11 | 1 | 72 | SEEK | MISSING_TARGET | 305 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 12 | 1 | 7 | KEEP | ACTIVE_FLEX | 307 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 4 |
| Jogador 8 | 12 | 1 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 12 | 1 | 15 | SEEK | MISSING_TARGET | 209 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 12 | 1 | 15 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 12 | 1 | 22 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 12 | 1 | 40 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 8 | 12 | 1 | 42 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 12 | 1 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 12 | 1 | 72 | SEEK | MISSING_TARGET | 305 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 13 | 1 | 7 | KEEP | ACTIVE_FLEX | 307 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 5 |
| Jogador 8 | 13 | 1 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 13 | 1 | 15 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 13 | 1 | 22 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 13 | 1 | 40 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 8 | 13 | 1 | 42 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 13 | 1 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 13 | 1 | 72 | SEEK | MISSING_TARGET | 305 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 14 | 1 | 7 | KEEP | ACTIVE_FLEX | 307 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 5 |
| Jogador 8 | 14 | 1 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 14 | 1 | 15 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 14 | 1 | 22 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 14 | 1 | 22 | SEEK | MISSING_TARGET | 213 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 14 | 1 | 40 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 8 | 14 | 1 | 42 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 14 | 1 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 14 | 1 | 72 | SEEK | MISSING_TARGET | 305 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 15 | 1 | 7 | KEEP | ACTIVE_FLEX | 307 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 5 |
| Jogador 8 | 15 | 1 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 15 | 1 | 15 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 15 | 1 | 22 | SEEK | MISSING_TARGET | 213 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 15 | 1 | 22 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 15 | 1 | 40 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 8 | 15 | 1 | 42 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 15 | 1 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 15 | 1 | 72 | SEEK | MISSING_TARGET | 305 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 16 | 1 | 7 | KEEP | ACTIVE_FLEX | 307 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 1 |
| Jogador 8 | 16 | 2 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 16 | 1 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 16 | 1 | 15 | SEEK | MISSING_TARGET | 204 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 16 | 1 | 22 | SEEK | MISSING_TARGET | 203 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 16 | 1 | 40 | KEEP | ACTIVE_FLEX | 306 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 8 | 16 | 2 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 8 | 16 | 1 | 42 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 16 | 1 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 16 | 2 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 16 | 2 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 16 | 2 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 16 | 2 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 16 | 1 | 72 | SEEK | MISSING_TARGET | 305 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 17 | 2 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 17 | 2 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 8 | 17 | 2 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 17 | 2 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 17 | 2 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 17 | 2 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 18 | 2 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 18 | 2 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 8 | 18 | 2 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 18 | 2 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 18 | 2 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 18 | 2 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 19 | 2 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 19 | 2 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 5 |
| Jogador 8 | 19 | 2 | 46 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 19 | 2 | 46 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 19 | 2 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 19 | 2 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 19 | 2 | 52 | SEEK | MISSING_TARGET | 508 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 19 | 2 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 20 | 2 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 20 | 3 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 20 | 3 | 9 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 20 | 3 | 16 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 20 | 3 | 39 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 20 | 2 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 8 | 20 | 3 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 20 | 2 | 46 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 20 | 3 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 20 | 2 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 20 | 2 | 52 | SEEK | MISSING_TARGET | 508 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 20 | 3 | 52 | SEEK | MISSING_TARGET | 510 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 2 |
| Jogador 8 | 20 | 3 | 52 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 20 | 3 | 56 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 20 | 2 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 21 | 3 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 21 | 3 | 9 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 21 | 3 | 16 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 21 | 3 | 39 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 21 | 3 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 21 | 3 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 21 | 3 | 52 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 21 | 3 | 56 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 22 | 3 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 22 | 3 | 9 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 22 | 3 | 16 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 22 | 3 | 39 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 22 | 3 | 39 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 22 | 3 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 22 | 3 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 22 | 3 | 52 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 22 | 3 | 56 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 23 | 3 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 23 | 3 | 9 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 23 | 3 | 16 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 23 | 3 | 39 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 23 | 3 | 39 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 23 | 3 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 23 | 3 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 23 | 3 | 52 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 23 | 3 | 56 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 24 | 3 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 24 | 4 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 24 | 3 | 9 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 24 | 3 | 16 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 24 | 3 | 39 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 24 | 3 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 24 | 4 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 4 |
| Jogador 8 | 24 | 3 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 24 | 4 | 46 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 24 | 4 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 24 | 3 | 52 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 24 | 4 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 24 | 3 | 56 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 24 | 4 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 25 | 5 | 3 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 25 | 4 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 25 | 5 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 25 | 5 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 25 | 5 | 26 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 25 | 5 | 36 | SEEK | MISSING_TARGET | 215 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 25 | 5 | 36 | SEEK | MISSING_TARGET | 205 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 25 | 4 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 8 | 25 | 5 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 25 | 5 | 41 | SEEK | MISSING_TARGET | 506 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 25 | 4 | 46 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 25 | 5 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 25 | 4 | 49 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 25 | 5 | 51 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 25 | 5 | 51 | SEEK | MISSING_TARGET | 207 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 25 | 4 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 25 | 5 | 56 | SEEK | MISSING_TARGET | 508 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 8 | 25 | 5 | 66 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 25 | 4 | 69 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 26 | 5 | 3 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 5 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 8 | 26 | 6 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 26 | 5 | 13 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 5 | 26 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 5 | 36 | SEEK | MISSING_TARGET | 205 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 5 | 40 | REPLACE | OUTSIDE_TARGET | 0 | 0.65 | 1 | 0 | Unidade não pertence à composição ativa e não foi identificada como bridge.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 8 | 26 | 6 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 3 |
| Jogador 8 | 26 | 5 | 41 | SEEK | MISSING_TARGET | 506 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 5 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 8 | 26 | 6 | 46 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 26 | 6 | 49 | SEEK | MISSING_TARGET | 307 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 6 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 26 | 5 | 51 | SEEK | MISSING_TARGET | 207 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 6 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 8 | 26 | 5 | 56 | SEEK | MISSING_TARGET | 508 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 2 |
| Jogador 8 | 26 | 5 | 66 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 26 | 6 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 27 | 6 | 7 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 8 | 27 | 7 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 27 | 7 | 29 | SEEK | MISSING_TARGET | 308 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 27 | 6 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado. | 1 |
| Jogador 8 | 27 | 6 | 40 | KEEP | ACTIVE_FLEX | 304 | 0.75 | 1 | 0 | Unidade prevista na composição ativa.; Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis.; A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado.; Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens. | 1 |
| Jogador 8 | 27 | 7 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 27 | 7 | 43 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 8 | 27 | 6 | 46 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 2 |
| Jogador 8 | 27 | 7 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 27 | 6 | 49 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 27 | 6 | 52 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 2 |
| Jogador 8 | 27 | 7 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 27 | 7 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 27 | 6 | 69 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 2 |
| Jogador 8 | 28 | 7 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 28 | 7 | 29 | SEEK | MISSING_TARGET | 308 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 28 | 7 | 29 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 28 | 7 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 28 | 7 | 43 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 8 | 28 | 7 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 28 | 7 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 28 | 7 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 29 | 7 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 29 | 7 | 29 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 29 | 7 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 29 | 7 | 43 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 8 | 29 | 7 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 29 | 7 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 29 | 7 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 30 | 7 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 30 | 7 | 29 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 30 | 7 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 30 | 7 | 43 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 30 | 7 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 30 | 7 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 30 | 7 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 31 | 7 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 31 | 7 | 29 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 31 | 7 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 31 | 7 | 43 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 4 |
| Jogador 8 | 31 | 7 | 43 | SEEK | MISSING_TARGET | 509 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 31 | 7 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 31 | 7 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 31 | 7 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 32 | 7 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 32 | 8 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 32 | 8 | 10 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 32 | 8 | 10 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 32 | 8 | 12 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 32 | 8 | 19 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 32 | 7 | 29 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 32 | 8 | 35 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 32 | 7 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 32 | 8 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 32 | 7 | 43 | SEEK | MISSING_TARGET | 509 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 32 | 8 | 43 | SEEK | MISSING_TARGET | 510 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 8 | 32 | 8 | 43 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 32 | 7 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 32 | 8 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 4 |
| Jogador 8 | 32 | 7 | 55 | SEEK | MISSING_TARGET | 302 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 32 | 7 | 68 | SEEK | MISSING_TARGET | 301 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 33 | 8 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 33 | 8 | 10 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 4 |
| Jogador 8 | 33 | 8 | 10 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 33 | 8 | 12 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 33 | 8 | 19 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 33 | 8 | 35 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 5 |
| Jogador 8 | 33 | 8 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 33 | 8 | 43 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 5 |
| Jogador 8 | 33 | 8 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 5 |
| Jogador 8 | 34 | 9 | 3 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 34 | 8 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 34 | 9 | 7 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 34 | 8 | 10 | SEEK | MISSING_TARGET | 502 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 34 | 8 | 12 | SEEK | MISSING_TARGET | 501 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 34 | 9 | 13 | SEEK | MISSING_TARGET | 209 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Oferta na loja contribui para o progresso de evolução desta unidade da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 34 | 8 | 19 | SEEK | MISSING_TARGET | 504 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 34 | 9 | 26 | SEEK | MISSING_TARGET | 507 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 34 | 8 | 35 | SEEK | MISSING_TARGET | 503 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 1 |
| Jogador 8 | 34 | 9 | 36 | SEEK | MISSING_TARGET | 202 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 34 | 8 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 34 | 9 | 40 | HOLD | OUTSIDE_TARGET | 10 | 0.65 | 1 | 0 | Risco de itens impede recomendar venda sem avaliação adicional.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 34 | 9 | 41 | SEEK | MISSING_TARGET | 506 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 34 | 8 | 43 | SEEK | MISSING_TARGET | 505 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 1 |
| Jogador 8 | 34 | 8 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 1 |
| Jogador 8 | 34 | 9 | 46 | HOLD | BRIDGE | 150 | 0.65 | 1 | 0 | Unidade fora do alvo final, mas identificada como ponte na transição ativa.; Cópias e investimento passado não são, isoladamente, motivo para KEEP. | 3 |
| Jogador 8 | 34 | 9 | 51 | SEEK | MISSING_TARGET | 201 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |
| Jogador 8 | 34 | 9 | 56 | SEEK | MISSING_TARGET | 508 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Core da composição ativa ainda não possuído; procurar a unidade. | 3 |
| Jogador 8 | 34 | 9 | 66 | SEEK | MISSING_TARGET | 303 | 0.35 | 0 | 0 | Unidade prevista na composição, mas ainda não possuída.; Unidade necessária para completar ou ativar trait relevante da composição.; Slot da composição ativa ainda não possuído; procurar quando viável. | 3 |

* Confiança é um score não calibrado, não uma probabilidade.

## Candidatos de ação

- accepted: 1171
- selected: 298

## Qualidade das evidências (enumeração emitida pela fonte)

- quality=0: 2577
- quality=2: 894

## Transições publicadas

- Nenhuma transição publicada no arquivo.

## Correlação com resultados posteriores

- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 26 → round 27 (composition vNone)
- round 27 → round 28 (composition vNone)
- round 28 → round 29 (composition vNone)
- round 29 → round 30 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 26 → round 27 (composition vNone)
- round 27 → round 28 (composition vNone)
- round 28 → round 29 (composition vNone)
- round 29 → round 30 (composition vNone)
- round 30 → round 31 (composition vNone)
- round 31 → round 32 (composition vNone)
- round 32 → round 33 (composition vNone)
- round 33 → round 34 (composition vNone)
- round 34 → round 35 (composition vNone)
- round 35 → round 36 (composition vNone)
- round 36 → round 37 (composition vNone)
- round 37 → round 38 (composition vNone)
- round 38 → round 39 (composition vNone)
- round 39 → round 40 (composition vNone)
- round 40 → round 41 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 26 → round 27 (composition vNone)
- round 27 → round 28 (composition vNone)
- round 28 → round 29 (composition vNone)
- round 29 → round 30 (composition vNone)
- round 30 → round 31 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 26 → round 27 (composition vNone)
- round 27 → round 28 (composition vNone)
- round 28 → round 29 (composition vNone)
- round 29 → round 30 (composition vNone)
- round 30 → round 31 (composition vNone)
- round 31 → round 32 (composition vNone)
- round 32 → round 33 (composition vNone)
- round 33 → round 34 (composition vNone)
- round 34 → round 35 (composition vNone)
- round 35 → round 36 (composition vNone)
- round 36 → round 37 (composition vNone)
- round 37 → round 38 (composition vNone)
- round 38 → round 39 (composition vNone)
- round 39 → round 40 (composition vNone)
- round 40 → round 41 (composition vNone)
- round 1 → round 2 (composition vNone)
- round 2 → round 3 (composition vNone)
- round 3 → round 4 (composition vNone)
- round 4 → round 5 (composition vNone)
- round 5 → round 6 (composition vNone)
- round 6 → round 7 (composition vNone)
- round 7 → round 8 (composition vNone)
- round 8 → round 9 (composition vNone)
- round 9 → round 10 (composition vNone)
- round 10 → round 11 (composition vNone)
- round 11 → round 12 (composition vNone)
- round 12 → round 13 (composition vNone)
- round 13 → round 14 (composition vNone)
- round 14 → round 15 (composition vNone)
- round 15 → round 16 (composition vNone)
- round 16 → round 17 (composition vNone)
- round 17 → round 18 (composition vNone)
- round 18 → round 19 (composition vNone)
- round 19 → round 20 (composition vNone)
- round 20 → round 21 (composition vNone)
- round 21 → round 22 (composition vNone)
- round 22 → round 23 (composition vNone)
- round 23 → round 24 (composition vNone)
- round 24 → round 25 (composition vNone)
- round 25 → round 26 (composition vNone)
- round 26 → round 27 (composition vNone)
- round 27 → round 28 (composition vNone)
- round 28 → round 29 (composition vNone)
- round 29 → round 30 (composition vNone)
- round 30 → round 31 (composition vNone)
- round 31 → round 32 (composition vNone)
- round 32 → round 33 (composition vNone)
- round 33 → round 34 (composition vNone)

## Integridade / parsing

- Sem erros de parsing.

### Motivos de stale

- no active composition: 859

Resultados posteriores são correlações observacionais, não prova de causalidade.
Este relatório é somente leitura: nenhuma recomendação é executada e nenhuma ação do PPO é alterada.

