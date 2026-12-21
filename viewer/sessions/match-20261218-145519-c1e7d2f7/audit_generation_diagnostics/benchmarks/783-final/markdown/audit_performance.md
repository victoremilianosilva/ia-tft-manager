# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 722.883 s.
- Pico de RSS observado pelo processo: 1576.7 MiB (1653313536 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 138.633768 | 132.296875 | 0.954 | 3651 | 26.336 | 18 | 1843477 | False |
| issue_deduplication | agregação/SQLite | completed | 0.021476 | 0.03125 | 1.455 | 240 | 11175.265 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.693076 | 1.140625 | 0.674 | 1063 | 627.851 | 11 | 1084888157 | False |
| strategic_direction_pivot | outras etapas | completed | 0.178727 | 0.15625 | 0.874 | 810 | 4532.052 | 11 | 1084888157 | False |
| integrated_correlation | agregação/SQLite | completed | 182.802881 | 164.0 | 0.897 | 1855 | 10.148 | 19 | 1085976853 | False |
| decision_context_audit | SQLite/contexto | completed | 18.323716 | 13.015625 | 0.71 | 761 | 41.531 | 11 | 754781 | False |
| action_evaluator_decisions | correlação de identidade | completed | 56.391536 | 51.671875 | 0.916 | 761 | 13.495 | 18 | 1843477 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 125.603954 | 116.875 | 0.931 | 761 | 6.059 | 20 | 1086035824 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 11.879844 | 11.171875 | 0.94 | 761 | 64.058 | 20 | 1086035824 | False |
| economic_controller_decisions | agregação econômica | completed | 3.329237 | 2.96875 | 0.892 | 1824 | 547.873 | 19 | 1085976853 | False |
| strategic_planner_decisions | agregação estratégica | completed | 2.994289 | 2.8125 | 0.939 | 1824 | 609.16 | 19 | 1085976853 | False |
| artifact_coverage | filesystem/SQLite | completed | 147.041016 | 135.984375 | 0.925 | 6400 | 43.525 | 29 | 1086162194 | False |
| markdown_consolidation | Markdown/agregação | completed | 33.595907 | 30.46875 | 0.907 | 56 | 1.667 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.393145 | 0.265625 | 0.676 | 56 | 142.441 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 182.802881 | 19 | 1085976853 |
| artifact_coverage (filesystem/SQLite) | 147.041016 | 29 | 1086162194 |
| player_logs (parsing/serialização) | 138.633768 | 18 | 1843477 |
| end_to_end_decision_trace (agregação multi-stream) | 125.603954 | 20 | 1086035824 |
| action_evaluator_decisions (correlação de identidade) | 56.391536 | 18 | 1843477 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 29 | 1086162194 | 147.041016 |
| end_to_end_decision_trace | 20 | 1086035824 | 125.603954 |
| planner_controller_coverage | 20 | 1086035824 | 11.879844 |
| integrated_correlation | 19 | 1085976853 | 182.802881 |
| economic_controller_decisions | 19 | 1085976853 | 3.329237 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
