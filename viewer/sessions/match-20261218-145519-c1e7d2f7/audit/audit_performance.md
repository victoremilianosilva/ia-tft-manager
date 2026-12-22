# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 806.736 s.
- Pico de RSS observado pelo processo: 1687.7 MiB (1769721856 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 130.666088 | 125.484375 | 0.96 | 3651 | 27.941 | 18 | 1847521 | False |
| issue_deduplication | agregação/SQLite | completed | 0.041454 | 0.046875 | 1.131 | 496 | 11965.07 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.846655 | 1.1875 | 0.643 | 1063 | 575.635 | 11 | 1084892201 | False |
| strategic_direction_pivot | outras etapas | completed | 0.167271 | 0.140625 | 0.841 | 810 | 4842.441 | 11 | 1084892201 | False |
| integrated_correlation | agregação/SQLite | completed | 245.67139 | 215.421875 | 0.877 | 2111 | 8.593 | 19 | 1085980897 | False |
| decision_context_audit | SQLite/contexto | completed | 19.458111 | 13.9375 | 0.716 | 761 | 39.11 | 11 | 758825 | False |
| action_evaluator_decisions | correlação de identidade | completed | 78.196899 | 67.734375 | 0.866 | 761 | 9.732 | 18 | 1847521 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 152.09529 | 132.984375 | 0.874 | 761 | 5.003 | 20 | 1086039868 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 12.792255 | 12.078125 | 0.944 | 761 | 59.489 | 20 | 1086039868 | False |
| economic_controller_decisions | agregação econômica | completed | 4.044124 | 3.671875 | 0.908 | 1824 | 451.025 | 19 | 1085980897 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.484047 | 3.453125 | 0.991 | 1824 | 523.529 | 19 | 1085980897 | False |
| artifact_coverage | filesystem/SQLite | completed | 119.36388 | 107.453125 | 0.9 | 6400 | 53.618 | 29 | 1086165451 | False |
| markdown_consolidation | Markdown/agregação | completed | 38.227499 | 33.515625 | 0.877 | 57 | 1.491 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.681461 | 0.34375 | 0.504 | 58 | 85.111 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 245.67139 | 19 | 1085980897 |
| end_to_end_decision_trace (agregação multi-stream) | 152.09529 | 20 | 1086039868 |
| player_logs (parsing/serialização) | 130.666088 | 18 | 1847521 |
| artifact_coverage (filesystem/SQLite) | 119.36388 | 29 | 1086165451 |
| action_evaluator_decisions (correlação de identidade) | 78.196899 | 18 | 1847521 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 29 | 1086165451 | 119.36388 |
| end_to_end_decision_trace | 20 | 1086039868 | 152.09529 |
| planner_controller_coverage | 20 | 1086039868 | 12.792255 |
| integrated_correlation | 19 | 1085980897 | 245.67139 |
| economic_controller_decisions | 19 | 1085980897 | 4.044124 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 8 | 23.781527 | 473 | 19.889 | 1084292758 |
| 6 | 21.547111 | 470 | 21.813 | 1084312484 |
| 2 | 20.59122 | 460 | 22.34 | 1084306053 |
| 3 | 17.188761 | 462 | 26.878 | 1084270968 |
| 4 | 13.513704 | 456 | 33.744 | 1084238940 |
| 1 | 12.898806 | 454 | 35.197 | 1084266328 |
| 7 | 10.721409 | 438 | 40.853 | 1084234010 |
| 5 | 10.32379 | 438 | 42.426 | 1084234163 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
