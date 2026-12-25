# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 872.079 s.
- Pico de RSS observado pelo processo: 3652.7 MiB (3830120448 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 120.100759 | 115.8125 | 0.964 | 4880 | 40.633 | 18 | 2749207 | False |
| issue_deduplication | agregação/SQLite | completed | 0.015804 | 0.015625 | 0.989 | 268 | 16957.732 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.164196 | 1.15625 | 0.993 | 1596 | 1370.903 | 11 | 1940480783 | False |
| strategic_direction_pivot | outras etapas | completed | 0.07948 | 0.078125 | 0.983 | 1181 | 14859.084 | 11 | 1940480783 | False |
| integrated_correlation | agregação/SQLite | completed | 229.622997 | 214.921875 | 0.936 | 3199 | 13.932 | 19 | 1942455063 | False |
| decision_context_audit | SQLite/contexto | completed | 11.524578 | 11.484375 | 0.997 | 1210 | 104.993 | 11 | 774927 | False |
| action_evaluator_decisions | correlação de identidade | completed | 70.549184 | 69.859375 | 0.99 | 1210 | 17.151 | 18 | 2749207 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 269.193375 | 213.421875 | 0.793 | 1210 | 4.495 | 20 | 1942532837 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 15.590814 | 15.421875 | 0.989 | 1210 | 77.61 | 20 | 1942532837 | False |
| economic_controller_decisions | agregação econômica | completed | 3.483284 | 3.4375 | 0.987 | 2806 | 805.562 | 19 | 1942455063 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.452675 | 3.40625 | 0.987 | 2806 | 812.703 | 19 | 1942455063 | False |
| artifact_coverage | filesystem/SQLite | completed | 111.140027 | 110.53125 | 0.995 | 9216 | 82.922 | 31 | 1942668820 | False |
| markdown_consolidation | Markdown/agregação | completed | 35.580682 | 35.34375 | 0.993 | 67 | 1.883 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.580655 | 0.203125 | 0.35 | 68 | 117.109 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| end_to_end_decision_trace (agregação multi-stream) | 269.193375 | 20 | 1942532837 |
| integrated_correlation (agregação/SQLite) | 229.622997 | 19 | 1942455063 |
| player_logs (parsing/serialização) | 120.100759 | 18 | 2749207 |
| artifact_coverage (filesystem/SQLite) | 111.140027 | 31 | 1942668820 |
| action_evaluator_decisions (correlação de identidade) | 70.549184 | 18 | 2749207 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 31 | 1942668820 | 111.140027 |
| end_to_end_decision_trace | 20 | 1942532837 | 269.193375 |
| planner_controller_coverage | 20 | 1942532837 | 15.590814 |
| integrated_correlation | 19 | 1942455063 | 229.622997 |
| economic_controller_decisions | 19 | 1942455063 | 3.483284 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 7 | 22.608714 | 605 | 26.76 | 1940041864 |
| 6 | 22.596863 | 610 | 26.995 | 1940086062 |
| 4 | 16.099763 | 610 | 37.889 | 1939996658 |
| 5 | 14.96577 | 606 | 40.492 | 1939946315 |
| 1 | 12.893334 | 608 | 47.156 | 1939913768 |
| 3 | 11.108345 | 608 | 54.734 | 1939890072 |
| 2 | 9.987506 | 629 | 62.979 | 1939886723 |
| 8 | 9.804385 | 604 | 61.605 | 1939859666 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
