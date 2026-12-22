# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 800.682 s.
- Pico de RSS observado pelo processo: 1734.2 MiB (1818492928 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 128.879553 | 124.34375 | 0.965 | 3651 | 28.329 | 18 | 1850907 | False |
| issue_deduplication | agregação/SQLite | completed | 0.03481 | 0.046875 | 1.347 | 496 | 14248.779 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 2.300012 | 1.25 | 0.543 | 1063 | 462.172 | 11 | 1084895587 | False |
| strategic_direction_pivot | outras etapas | completed | 0.147729 | 0.125 | 0.846 | 810 | 5483.013 | 11 | 1084895587 | False |
| integrated_correlation | agregação/SQLite | completed | 249.081412 | 221.5625 | 0.89 | 2111 | 8.475 | 19 | 1085984283 | False |
| decision_context_audit | SQLite/contexto | completed | 17.928691 | 13.3125 | 0.743 | 761 | 42.446 | 11 | 762211 | False |
| action_evaluator_decisions | correlação de identidade | completed | 76.606602 | 65.34375 | 0.853 | 761 | 9.934 | 18 | 1850907 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 146.800988 | 129.9375 | 0.885 | 761 | 5.184 | 20 | 1086043254 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 14.505892 | 11.96875 | 0.825 | 761 | 52.461 | 20 | 1086043254 | False |
| economic_controller_decisions | agregação econômica | completed | 4.07222 | 3.625 | 0.89 | 1824 | 447.913 | 19 | 1085984283 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.454868 | 3.40625 | 0.986 | 1824 | 527.951 | 19 | 1085984283 | False |
| artifact_coverage | filesystem/SQLite | completed | 117.971618 | 107.546875 | 0.912 | 6400 | 54.25 | 29 | 1086168837 | False |
| markdown_consolidation | Markdown/agregação | completed | 38.193391 | 33.203125 | 0.869 | 57 | 1.492 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.703939 | 0.40625 | 0.577 | 58 | 82.394 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 249.081412 | 19 | 1085984283 |
| end_to_end_decision_trace (agregação multi-stream) | 146.800988 | 20 | 1086043254 |
| player_logs (parsing/serialização) | 128.879553 | 18 | 1850907 |
| artifact_coverage (filesystem/SQLite) | 117.971618 | 29 | 1086168837 |
| action_evaluator_decisions (correlação de identidade) | 76.606602 | 18 | 1850907 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 29 | 1086168837 | 117.971618 |
| end_to_end_decision_trace | 20 | 1086043254 | 146.800988 |
| planner_controller_coverage | 20 | 1086043254 | 14.505892 |
| integrated_correlation | 19 | 1085984283 | 249.081412 |
| economic_controller_decisions | 19 | 1085984283 | 4.07222 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 8 | 22.147266 | 473 | 21.357 | 1084292758 |
| 6 | 21.361904 | 470 | 22.002 | 1084312484 |
| 2 | 20.853298 | 460 | 22.059 | 1084306053 |
| 3 | 17.572134 | 462 | 26.292 | 1084270968 |
| 4 | 13.311673 | 456 | 34.256 | 1084238940 |
| 1 | 12.855005 | 454 | 35.317 | 1084266328 |
| 7 | 10.543813 | 438 | 41.541 | 1084234010 |
| 5 | 10.128592 | 438 | 43.244 | 1084234163 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
