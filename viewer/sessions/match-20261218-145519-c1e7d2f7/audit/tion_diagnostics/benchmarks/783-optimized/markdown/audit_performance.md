# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 719.034 s.
- Pico de RSS observado pelo processo: 1774.3 MiB (1860534272 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 128.779461 | 124.28125 | 0.965 | 3651 | 28.351 | 18 | 1845475 | False |
| issue_deduplication | agregação/SQLite | completed | 0.025093 | 0.03125 | 1.245 | 240 | 9564.42 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.611311 | 1.21875 | 0.756 | 1063 | 659.711 | 11 | 1084890155 | False |
| strategic_direction_pivot | outras etapas | completed | 0.115391 | 0.109375 | 0.948 | 810 | 7019.612 | 11 | 1084890155 | False |
| integrated_correlation | agregação/SQLite | completed | 186.490147 | 168.484375 | 0.903 | 1855 | 9.947 | 19 | 1085978851 | False |
| decision_context_audit | SQLite/contexto | completed | 20.761 | 13.546875 | 0.653 | 761 | 36.655 | 11 | 756779 | False |
| action_evaluator_decisions | correlação de identidade | completed | 67.323332 | 56.234375 | 0.835 | 761 | 11.304 | 18 | 1845475 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 141.077528 | 124.9375 | 0.886 | 761 | 5.394 | 20 | 1086037822 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 11.564901 | 11.5 | 0.994 | 761 | 65.803 | 20 | 1086037822 | False |
| economic_controller_decisions | agregação econômica | completed | 3.40956 | 3.09375 | 0.907 | 1824 | 534.966 | 19 | 1085978851 | False |
| strategic_planner_decisions | agregação estratégica | completed | 2.975503 | 2.90625 | 0.977 | 1824 | 613.006 | 19 | 1085978851 | False |
| artifact_coverage | filesystem/SQLite | completed | 121.950148 | 114.0 | 0.935 | 6400 | 52.48 | 29 | 1086163405 | False |
| markdown_consolidation | Markdown/agregação | completed | 32.704517 | 29.375 | 0.898 | 56 | 1.712 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.245655 | 0.234375 | 0.954 | 56 | 227.962 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 186.490147 | 19 | 1085978851 |
| end_to_end_decision_trace (agregação multi-stream) | 141.077528 | 20 | 1086037822 |
| player_logs (parsing/serialização) | 128.779461 | 18 | 1845475 |
| artifact_coverage (filesystem/SQLite) | 121.950148 | 29 | 1086163405 |
| action_evaluator_decisions (correlação de identidade) | 67.323332 | 18 | 1845475 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 29 | 1086163405 | 121.950148 |
| end_to_end_decision_trace | 20 | 1086037822 | 141.077528 |
| planner_controller_coverage | 20 | 1086037822 | 11.564901 |
| integrated_correlation | 19 | 1085978851 | 186.490147 |
| economic_controller_decisions | 19 | 1085978851 | 3.40956 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 8 | 21.806859 | 473 | 21.69 | 1084292758 |
| 6 | 21.288664 | 470 | 22.077 | 1084312484 |
| 2 | 20.667727 | 460 | 22.257 | 1084306053 |
| 3 | 17.316397 | 462 | 26.68 | 1084270968 |
| 1 | 13.482351 | 454 | 33.674 | 1084266328 |
| 4 | 13.370735 | 456 | 34.104 | 1084238940 |
| 7 | 10.459896 | 438 | 41.874 | 1084234010 |
| 5 | 10.30674 | 438 | 42.496 | 1084234163 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
