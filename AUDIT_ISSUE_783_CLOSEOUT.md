# Fechamento da auditoria Viewer — issue #783

## Escopo deste fechamento

Este documento consolida os dois itens finais que estavam impedindo o encerramento da issue: reconciliação das contagens da sessão e leitura correta das evidências de performance. O bundle gerado para a sessão `match-20261218-145519-c1e7d2f7` permanece em `viewer/sessions/match-20261218-145519-c1e7d2f7/audit/`; sua integridade foi validada pelo usuário com `ok=true`, sem erros, e 58 arquivos verificados.

## 1. Reconciliação das decisões e do Evaluator

As contagens finais publicadas em `audit_reconciliacao_metricas.md` são:

- 761 contextos de decisão PPO.
- 761 ações pareadas por identidade nativa v2.
- 790 ações no contador PPO e 792 eventos de ação no stream completo.
- 2 eventos forced/fallback, mantidos separados e sem contexto PPO artificial.
- Delta de 29 ações entre o contador PPO e os pareamentos exatos. Essas ações não foram pareadas por proximidade temporal.
- 31 ações com identidade indisponível no contador de identidade; esse total inclui os 2 eventos forced/fallback. Portanto, não deve ser somado novamente ao delta de 29.
- 256 registros classificados como origem da ação indisponível. Essa dimensão de proveniência é apresentada separadamente e não deve ser somada às categorias de pareamento.
- 541 contextos com Evaluator disponível, 212 stale e 8 indisponíveis. Os 212 stale têm o motivo `diagnostic_round_does_not_match_current_native_snapshot` e continuam excluídos da comparação válida.

As 51 lacunas de `player_decision_sequence`, as 0 lacunas de `engine_global_sequence` e as 0 lacunas de `session_event_sequence` pertencem a domínios distintos. Não representam uma divergência de um mesmo contador: medem, respectivamente, a sequência PPO local por jogador, a sequência global do Engine e a sequência persistida de eventos do Viewer.

**Conclusão:** a reconciliação explicita os domínios e as categorias sem inventar pareamentos, preencher identidades ausentes ou tratar contextos stale como válidos. O delta residual de 29 ações permanece visível como não pareado, em vez de ser mascarado.

## 2. Performance e limite das evidências

O relatório final `audit_performance.md` registra 14 etapas concluídas, cuja soma é **806.736 s**, e pico de RSS de **1,687.7 MiB**. O relatório também apresenta throughput por etapa e identifica os maiores custos observados, com destaque para `integrated_correlation` (245.671 s), `end_to_end_decision_trace` (152.095 s), `player_logs` (130.666 s) e `artifact_coverage` (119.364 s).

A soma de 806.736 s é explicitamente a soma das etapas instrumentadas; não é apresentada como duração end-to-end da geração. As evidências históricas registradas na PR #784 incluem baseline de 976.286 s, uma execução de 886.241 s e outra de 925.665 s. Como essas medições não comprovam uma execução end-to-end final, no mesmo ambiente e após todas as correções, elas não são usadas aqui para afirmar ganho ou regressão causal.

O overhead incremental da instrumentação habilitada versus desabilitada também **não foi isolado em um experimento A/B final**. Não há, portanto, alegação de overhead zero nem de melhoria de performance comprovada. O que está comprovado nesta entrega é a telemetria por etapa, o RSS observado e a manutenção da auditoria como ferramenta opt-in, fora do caminho normal de inferência e treinamento, sem inferência PPO adicional ou chamada extra ao Evaluator.

**Conclusão:** a evidência de performance disponível fica documentada sem misturar soma de etapas com duração total e sem fabricar comparação A/B. A medição end-to-end comparável e o overhead incremental isolado ficam explicitamente fora do escopo de encerramento desta rodada e podem ser retomados em trabalho futuro, se necessário.

## Decisão de fechamento

A issue #783 é encerrada com base nas correções de integridade, reconciliação explícita, proveniência, benchmark por etapa e validação do bundle já entregues. Os limites acima ficam registrados para evitar que números incomparáveis sejam apresentados como prova de performance. Não se exige nova rodada de auditoria nem busca por paridade artificial de 100% para concluir esta entrega.
