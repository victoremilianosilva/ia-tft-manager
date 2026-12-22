<!-- source: audit_report_geral.md; part: 2/2 -->
## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- A geometria nativa 4x7 row-major, combinada às regras de PositioningEngine, BoardEvaluation e NativeSpatialContext, estabelece as linhas 0-1 como frontline; o Viewer só aplica essa convenção após validar o contrato geométrico do snapshot.
- Alertas role/linha com orientação comprovada são revisões estruturais de baixa severidade, não erros táticos: alcance, ameaças e proteção contextual ainda precisam de evidência.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
