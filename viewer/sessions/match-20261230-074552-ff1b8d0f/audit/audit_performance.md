# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 1138.420 s.
- Pico de RSS observado pelo processo: 2700.1 MiB (2831282176 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 139.297443 | 132.296875 | 0.95 | 3857 | 27.689 | 19 | 1838336 | False |
| issue_deduplication | agregação/SQLite | completed | 0.030242 | 0.015625 | 0.517 | 285 | 9423.98 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 2.073293 | 1.40625 | 0.678 | 1024 | 493.9 | 12 | 1156411714 | False |
| strategic_direction_pivot | outras etapas | completed | 0.171705 | 0.109375 | 0.637 | 790 | 4600.914 | 12 | 1156411714 | False |
| integrated_correlation | agregação/SQLite | completed | 318.016014 | 274.84375 | 0.864 | 2055 | 6.462 | 20 | 1157438720 | False |
| decision_context_audit | SQLite/contexto | completed | 19.611203 | 16.078125 | 0.82 | 746 | 38.039 | 12 | 811330 | False |
| action_evaluator_decisions | correlação de identidade | completed | 97.537689 | 85.703125 | 0.879 | 746 | 7.648 | 19 | 1838336 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 285.594186 | 257.4375 | 0.901 | 746 | 2.612 | 21 | 1157528015 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 18.534315 | 18.0 | 0.971 | 746 | 40.25 | 21 | 1157528015 | False |
| economic_controller_decisions | agregação econômica | completed | 4.125426 | 3.765625 | 0.913 | 1770 | 429.047 | 20 | 1157438720 | False |
| strategic_planner_decisions | agregação estratégica | completed | 4.539324 | 4.34375 | 0.957 | 1770 | 389.926 | 20 | 1157438720 | False |
| artifact_coverage | filesystem/SQLite | completed | 153.849811 | 143.921875 | 0.935 | 6656 | 43.263 | 31 | 1157632889 | False |
| markdown_consolidation | Markdown/agregação | completed | 93.975197 | 81.640625 | 0.869 | 60 | 0.638 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 1.063929 | 0.703125 | 0.661 | 61 | 57.335 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 318.016014 | 20 | 1157438720 |
| end_to_end_decision_trace (agregação multi-stream) | 285.594186 | 21 | 1157528015 |
| artifact_coverage (filesystem/SQLite) | 153.849811 | 31 | 1157632889 |
| player_logs (parsing/serialização) | 139.297443 | 19 | 1838336 |
| action_evaluator_decisions (correlação de identidade) | 97.537689 | 19 | 1838336 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 31 | 1157632889 | 153.849811 |
| end_to_end_decision_trace | 21 | 1157528015 | 285.594186 |
| planner_controller_coverage | 21 | 1157528015 | 18.534315 |
| integrated_correlation | 20 | 1157438720 | 318.016014 |
| economic_controller_decisions | 20 | 1157438720 | 4.125426 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 7 | 25.202244 | 480 | 19.046 | 1155743352 |
| 6 | 23.554612 | 479 | 20.336 | 1155787906 |
| 2 | 20.988881 | 475 | 22.631 | 1155751296 |
| 8 | 17.073403 | 493 | 28.875 | 1155713319 |
| 4 | 15.325518 | 485 | 31.647 | 1155709873 |
| 3 | 14.694919 | 487 | 33.141 | 1155709381 |
| 5 | 11.674531 | 477 | 40.858 | 1155703123 |
| 1 | 10.687612 | 481 | 45.005 | 1155711828 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
