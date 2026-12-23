# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 826.652 s.
- Pico de RSS observado pelo processo: 1808.6 MiB (1896464384 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 104.83028 | 99.984375 | 0.954 | 3689 | 35.19 | 18 | 1733379 | False |
| issue_deduplication | agregação/SQLite | completed | 0.053249 | 0.03125 | 0.587 | 310 | 5821.706 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.370002 | 1.09375 | 0.798 | 947 | 691.24 | 11 | 991011794 | False |
| strategic_direction_pivot | outras etapas | completed | 0.151486 | 0.09375 | 0.619 | 711 | 4693.503 | 11 | 991011794 | False |
| integrated_correlation | agregação/SQLite | completed | 229.946034 | 202.0625 | 0.879 | 1901 | 8.267 | 19 | 991978243 | False |
| decision_context_audit | SQLite/contexto | completed | 20.149626 | 11.40625 | 0.566 | 685 | 33.996 | 11 | 766930 | False |
| action_evaluator_decisions | correlação de identidade | completed | 69.057675 | 59.171875 | 0.857 | 685 | 9.919 | 18 | 1733379 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 234.567024 | 209.546875 | 0.893 | 685 | 2.92 | 20 | 992055074 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 15.585339 | 13.65625 | 0.876 | 685 | 43.952 | 20 | 992055074 | False |
| economic_controller_decisions | agregação econômica | completed | 3.795875 | 3.40625 | 0.897 | 1632 | 429.94 | 19 | 991978243 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.571757 | 3.453125 | 0.967 | 1632 | 456.918 | 19 | 991978243 | False |
| artifact_coverage | filesystem/SQLite | completed | 104.662407 | 98.109375 | 0.937 | 6144 | 58.703 | 31 | 992198345 | False |
| markdown_consolidation | Markdown/agregação | completed | 38.177777 | 34.296875 | 0.898 | 54 | 1.414 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.733408 | 0.4375 | 0.597 | 55 | 74.992 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| end_to_end_decision_trace (agregação multi-stream) | 234.567024 | 20 | 992055074 |
| integrated_correlation (agregação/SQLite) | 229.946034 | 19 | 991978243 |
| player_logs (parsing/serialização) | 104.83028 | 18 | 1733379 |
| artifact_coverage (filesystem/SQLite) | 104.662407 | 31 | 992198345 |
| action_evaluator_decisions (correlação de identidade) | 69.057675 | 18 | 1733379 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 31 | 992198345 | 104.662407 |
| end_to_end_decision_trace | 20 | 992055074 | 234.567024 |
| planner_controller_coverage | 20 | 992055074 | 15.585339 |
| integrated_correlation | 19 | 991978243 | 229.946034 |
| economic_controller_decisions | 19 | 991978243 | 3.795875 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 7 | 18.323656 | 456 | 24.886 | 990383370 |
| 6 | 17.908568 | 457 | 25.519 | 990405698 |
| 2 | 13.697159 | 463 | 33.803 | 990373586 |
| 5 | 12.313256 | 457 | 37.114 | 990370698 |
| 3 | 11.64998 | 463 | 39.743 | 990350838 |
| 8 | 11.149415 | 459 | 41.168 | 990347882 |
| 4 | 10.358996 | 467 | 45.082 | 990343295 |
| 1 | 9.357015 | 467 | 49.909 | 990349994 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
