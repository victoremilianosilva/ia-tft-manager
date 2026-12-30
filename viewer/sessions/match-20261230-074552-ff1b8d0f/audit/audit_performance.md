# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 1126.810 s.
- Pico de RSS observado pelo processo: 2689.0 MiB (2819588096 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 132.380071 | 126.765625 | 0.958 | 3857 | 29.136 | 19 | 1839099 | False |
| issue_deduplication | agregação/SQLite | completed | 0.027678 | 0.015625 | 0.565 | 285 | 10296.987 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 2.249809 | 1.5 | 0.667 | 1024 | 455.15 | 12 | 1156412477 | False |
| strategic_direction_pivot | outras etapas | completed | 0.167623 | 0.109375 | 0.653 | 790 | 4712.957 | 12 | 1156412477 | False |
| integrated_correlation | agregação/SQLite | completed | 299.202544 | 266.84375 | 0.892 | 2055 | 6.868 | 20 | 1157439483 | False |
| decision_context_audit | SQLite/contexto | completed | 19.470106 | 14.46875 | 0.743 | 746 | 38.315 | 12 | 812093 | False |
| action_evaluator_decisions | correlação de identidade | completed | 101.706352 | 89.875 | 0.884 | 746 | 7.335 | 19 | 1839099 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 312.653012 | 276.421875 | 0.884 | 746 | 2.386 | 21 | 1157529139 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 22.085956 | 20.703125 | 0.937 | 746 | 33.777 | 21 | 1157529139 | False |
| economic_controller_decisions | agregação econômica | completed | 4.253141 | 3.90625 | 0.918 | 1770 | 416.163 | 20 | 1157439483 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.715369 | 3.65625 | 0.984 | 1770 | 476.4 | 20 | 1157439483 | False |
| artifact_coverage | filesystem/SQLite | completed | 137.647336 | 129.453125 | 0.94 | 6656 | 48.355 | 32 | 1157647142 | False |
| markdown_preparation | outras etapas | completed | 90.52308 | 77.421875 | 0.855 | 38 | 0.42 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.727583 | 0.46875 | 0.644 | 41 | 56.351 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| end_to_end_decision_trace (agregação multi-stream) | 312.653012 | 21 | 1157529139 |
| integrated_correlation (agregação/SQLite) | 299.202544 | 20 | 1157439483 |
| artifact_coverage (filesystem/SQLite) | 137.647336 | 32 | 1157647142 |
| player_logs (parsing/serialização) | 132.380071 | 19 | 1839099 |
| action_evaluator_decisions (correlação de identidade) | 101.706352 | 19 | 1839099 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 32 | 1157647142 | 137.647336 |
| end_to_end_decision_trace | 21 | 1157529139 | 312.653012 |
| planner_controller_coverage | 21 | 1157529139 | 22.085956 |
| integrated_correlation | 20 | 1157439483 | 299.202544 |
| economic_controller_decisions | 20 | 1157439483 | 4.253141 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 7 | 23.078438 | 480 | 20.799 | 1155743352 |
| 6 | 22.57924 | 479 | 21.214 | 1155787906 |
| 2 | 19.875016 | 475 | 23.899 | 1155751296 |
| 8 | 16.73696 | 493 | 29.456 | 1155713319 |
| 4 | 14.797147 | 485 | 32.777 | 1155709873 |
| 3 | 14.299005 | 487 | 34.058 | 1155709381 |
| 5 | 10.802051 | 477 | 44.158 | 1155703123 |
| 1 | 10.138475 | 481 | 47.443 | 1155711828 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
