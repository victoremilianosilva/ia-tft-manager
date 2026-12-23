# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 39957.903 s.
- Pico de RSS observado pelo processo: 1759.6 MiB (1845104640 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 209.116138 | 195.890625 | 0.937 | 3689 | 17.641 | 18 | 1728660 | False |
| issue_deduplication | agregação/SQLite | completed | 0.062275 | 0.046875 | 0.753 | 310 | 4977.921 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 2.365609 | 1.78125 | 0.753 | 947 | 400.32 | 11 | 991007075 | False |
| strategic_direction_pivot | outras etapas | completed | 0.166959 | 0.15625 | 0.936 | 711 | 4258.531 | 11 | 991007075 | False |
| integrated_correlation | agregação/SQLite | completed | 39030.583479 | 352.578125 | 0.009 | 1901 | 0.049 | 19 | 991973524 | False |
| decision_context_audit | SQLite/contexto | completed | 15.801193 | 13.375 | 0.846 | 685 | 43.351 | 11 | 762211 | False |
| action_evaluator_decisions | correlação de identidade | completed | 83.27671 | 69.125 | 0.83 | 685 | 8.226 | 18 | 1728660 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 367.095775 | 332.390625 | 0.905 | 685 | 1.866 | 20 | 992042514 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 19.084131 | 17.65625 | 0.925 | 685 | 35.894 | 20 | 992042514 | False |
| economic_controller_decisions | agregação econômica | completed | 5.589079 | 5.28125 | 0.945 | 1632 | 291.998 | 19 | 991973524 | False |
| strategic_planner_decisions | agregação estratégica | completed | 4.20117 | 4.171875 | 0.993 | 1632 | 388.463 | 19 | 991973524 | False |
| artifact_coverage | filesystem/SQLite | completed | 154.057271 | 140.25 | 0.91 | 6144 | 39.881 | 31 | 992193626 | False |
| markdown_consolidation | Markdown/agregação | completed | 65.760181 | 47.703125 | 0.725 | 54 | 0.821 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.743191 | 0.34375 | 0.463 | 55 | 74.005 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 39030.583479 | 19 | 991973524 |
| end_to_end_decision_trace (agregação multi-stream) | 367.095775 | 20 | 992042514 |
| player_logs (parsing/serialização) | 209.116138 | 18 | 1728660 |
| artifact_coverage (filesystem/SQLite) | 154.057271 | 31 | 992193626 |
| action_evaluator_decisions (correlação de identidade) | 83.27671 | 18 | 1728660 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 31 | 992193626 | 154.057271 |
| end_to_end_decision_trace | 20 | 992042514 | 367.095775 |
| planner_controller_coverage | 20 | 992042514 | 19.084131 |
| integrated_correlation | 19 | 991973524 | 39030.583479 |
| economic_controller_decisions | 19 | 991973524 | 5.589079 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 7 | 37.064893 | 456 | 12.303 | 990383370 |
| 6 | 35.524282 | 457 | 12.864 | 990405698 |
| 2 | 31.475203 | 463 | 14.71 | 990373586 |
| 5 | 23.568111 | 457 | 19.391 | 990370698 |
| 3 | 22.101554 | 463 | 20.949 | 990350838 |
| 1 | 20.111472 | 467 | 23.221 | 990349994 |
| 8 | 19.711193 | 459 | 23.286 | 990347882 |
| 4 | 19.426326 | 467 | 24.04 | 990343295 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
