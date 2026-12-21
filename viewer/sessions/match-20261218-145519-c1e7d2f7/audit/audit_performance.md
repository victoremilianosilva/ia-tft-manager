# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 699.640 s.
- Pico de RSS observado pelo processo: 1569.4 MiB (1645670400 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 135.811718 | 131.546875 | 0.969 | 3651 | 26.883 | 18 | 1836842 | False |
| issue_deduplication | agregação/SQLite | completed | 0.024361 | 0.03125 | 1.283 | 240 | 9851.812 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.652489 | 1.125 | 0.681 | 1063 | 643.272 | 11 | 1084881522 | False |
| strategic_direction_pivot | outras etapas | completed | 0.157442 | 0.15625 | 0.992 | 810 | 5144.752 | 11 | 1084881522 | False |
| integrated_correlation | agregação/SQLite | completed | 180.517944 | 165.140625 | 0.915 | 1855 | 10.276 | 19 | 1085970218 | False |
| decision_context_audit | SQLite/contexto | completed | 20.763807 | 13.28125 | 0.64 | 761 | 36.65 | 11 | 748146 | False |
| action_evaluator_decisions | correlação de identidade | completed | 62.685586 | 54.453125 | 0.869 | 761 | 12.14 | 18 | 1836842 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 127.417357 | 117.71875 | 0.924 | 761 | 5.972 | 20 | 1086029189 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 12.159735 | 11.515625 | 0.947 | 761 | 62.584 | 20 | 1086029189 | False |
| economic_controller_decisions | agregação econômica | completed | 4.131571 | 3.265625 | 0.79 | 1824 | 441.479 | 19 | 1085970218 | False |
| strategic_planner_decisions | agregação estratégica | completed | 2.912999 | 2.828125 | 0.971 | 1824 | 626.159 | 19 | 1085970218 | False |
| artifact_coverage | filesystem/SQLite | completed | 119.017918 | 108.609375 | 0.913 | 6400 | 53.773 | 29 | 1086155844 | False |
| markdown_consolidation | Markdown/agregação | completed | 32.216239 | 29.46875 | 0.915 | 56 | 1.738 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.171016 | 0.15625 | 0.914 | 56 | 327.455 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 180.517944 | 19 | 1085970218 |
| player_logs (parsing/serialização) | 135.811718 | 18 | 1836842 |
| end_to_end_decision_trace (agregação multi-stream) | 127.417357 | 20 | 1086029189 |
| artifact_coverage (filesystem/SQLite) | 119.017918 | 29 | 1086155844 |
| action_evaluator_decisions (correlação de identidade) | 62.685586 | 18 | 1836842 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 29 | 1086155844 | 119.017918 |
| end_to_end_decision_trace | 20 | 1086029189 | 127.417357 |
| planner_controller_coverage | 20 | 1086029189 | 12.159735 |
| integrated_correlation | 19 | 1085970218 | 180.517944 |
| economic_controller_decisions | 19 | 1085970218 | 4.131571 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
