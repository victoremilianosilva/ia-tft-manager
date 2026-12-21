# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 735.761 s.
- Pico de RSS observado pelo processo: 1590.2 MiB (1667444736 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 142.105134 | 136.46875 | 0.96 | 3651 | 25.692 | 18 | 1835298 | False |
| issue_deduplication | agregação/SQLite | completed | 0.025411 | 0.0 | 0.0 | 240 | 9444.729 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 2.141835 | 1.21875 | 0.569 | 1063 | 496.303 | 11 | 1084879978 | False |
| strategic_direction_pivot | outras etapas | completed | 0.164728 | 0.171875 | 1.043 | 810 | 4917.197 | 11 | 1084879978 | False |
| integrated_correlation | agregação/SQLite | completed | 188.302172 | 167.5625 | 0.89 | 1855 | 9.851 | 19 | 1085968674 | False |
| decision_context_audit | SQLite/contexto | completed | 24.255932 | 13.671875 | 0.564 | 761 | 31.374 | 11 | 746602 | False |
| action_evaluator_decisions | correlação de identidade | completed | 64.93475 | 53.15625 | 0.819 | 761 | 11.719 | 18 | 1835298 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 137.639535 | 122.265625 | 0.888 | 761 | 5.529 | 20 | 1086027645 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 13.454089 | 13.203125 | 0.981 | 761 | 56.563 | 20 | 1086027645 | False |
| economic_controller_decisions | agregação econômica | completed | 3.540162 | 3.15625 | 0.892 | 1824 | 515.231 | 19 | 1085968674 | False |
| strategic_planner_decisions | agregação estratégica | completed | 2.891459 | 2.859375 | 0.989 | 1824 | 630.823 | 19 | 1085968674 | False |
| artifact_coverage | filesystem/SQLite | completed | 123.573189 | 109.125 | 0.883 | 6400 | 51.791 | 29 | 1086155369 | False |
| markdown_consolidation | Markdown/agregação | completed | 32.570667 | 29.40625 | 0.903 | 56 | 1.719 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.161892 | 0.140625 | 0.869 | 56 | 345.91 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 188.302172 | 19 | 1085968674 |
| player_logs (parsing/serialização) | 142.105134 | 18 | 1835298 |
| end_to_end_decision_trace (agregação multi-stream) | 137.639535 | 20 | 1086027645 |
| artifact_coverage (filesystem/SQLite) | 123.573189 | 29 | 1086155369 |
| action_evaluator_decisions (correlação de identidade) | 64.93475 | 18 | 1835298 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 29 | 1086155369 | 123.573189 |
| end_to_end_decision_trace | 20 | 1086027645 | 137.639535 |
| planner_controller_coverage | 20 | 1086027645 | 13.454089 |
| integrated_correlation | 19 | 1085968674 | 188.302172 |
| economic_controller_decisions | 19 | 1085968674 | 3.540162 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
