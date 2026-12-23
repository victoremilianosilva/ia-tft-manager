# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 1137.980 s.
- Pico de RSS observado pelo processo: 1748.9 MiB (1833897984 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 153.756358 | 149.0 | 0.969 | 3689 | 23.993 | 18 | 1728660 | False |
| issue_deduplication | agregação/SQLite | completed | 0.044779 | 0.03125 | 0.698 | 310 | 6922.888 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 2.539339 | 1.65625 | 0.652 | 947 | 372.932 | 11 | 991007075 | False |
| strategic_direction_pivot | outras etapas | completed | 0.236615 | 0.171875 | 0.726 | 711 | 3004.881 | 11 | 991007075 | False |
| integrated_correlation | agregação/SQLite | completed | 326.617385 | 283.65625 | 0.868 | 1901 | 5.82 | 19 | 991973524 | False |
| decision_context_audit | SQLite/contexto | completed | 19.252421 | 16.28125 | 0.846 | 685 | 35.58 | 11 | 762211 | False |
| action_evaluator_decisions | correlação de identidade | completed | 102.480014 | 77.515625 | 0.756 | 685 | 6.684 | 18 | 1728660 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 345.074047 | 323.765625 | 0.938 | 685 | 1.985 | 20 | 992042514 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 14.489301 | 13.390625 | 0.924 | 685 | 47.276 | 20 | 992042514 | False |
| economic_controller_decisions | agregação econômica | completed | 3.727119 | 3.359375 | 0.901 | 1632 | 437.872 | 19 | 991973524 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.352485 | 3.28125 | 0.979 | 1632 | 486.803 | 19 | 991973524 | False |
| artifact_coverage | filesystem/SQLite | completed | 124.39544 | 112.421875 | 0.904 | 6144 | 49.391 | 31 | 992193626 | False |
| markdown_consolidation | Markdown/agregação | completed | 41.171041 | 37.171875 | 0.903 | 54 | 1.312 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.844124 | 0.28125 | 0.333 | 55 | 65.156 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| end_to_end_decision_trace (agregação multi-stream) | 345.074047 | 20 | 992042514 |
| integrated_correlation (agregação/SQLite) | 326.617385 | 19 | 991973524 |
| player_logs (parsing/serialização) | 153.756358 | 18 | 1728660 |
| artifact_coverage (filesystem/SQLite) | 124.39544 | 31 | 992193626 |
| action_evaluator_decisions (correlação de identidade) | 102.480014 | 18 | 1728660 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 31 | 992193626 | 124.39544 |
| end_to_end_decision_trace | 20 | 992042514 | 345.074047 |
| planner_controller_coverage | 20 | 992042514 | 14.489301 |
| integrated_correlation | 19 | 991973524 | 326.617385 |
| economic_controller_decisions | 19 | 991973524 | 3.727119 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 7 | 28.619568 | 456 | 15.933 | 990383370 |
| 6 | 28.61725 | 457 | 15.969 | 990405698 |
| 5 | 18.96591 | 457 | 24.096 | 990370698 |
| 2 | 17.469054 | 463 | 26.504 | 990373586 |
| 3 | 16.847939 | 463 | 27.481 | 990350838 |
| 8 | 15.612097 | 459 | 29.4 | 990347882 |
| 4 | 15.597407 | 467 | 29.941 | 990343295 |
| 1 | 11.941188 | 467 | 39.108 | 990349994 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
