# Performance da geração da auditoria

- Etapas registradas: 14.
- Soma das durações das etapas concluídas: 1006.371 s.
- Pico de RSS observado pelo processo: 1733.2 MiB (1817374720 bytes).
- Telemetria das etapas listadas completa: sim.

| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| player_logs | parsing/serialização | completed | 124.134798 | 118.4375 | 0.954 | 3665 | 29.524 | 19 | 1821209 | False |
| issue_deduplication | agregação/SQLite | completed | 0.035457 | 0.015625 | 0.441 | 232 | 6543.137 | 0 | 0 | — |
| composition_diagnostics | diagnóstico de composição | completed | 1.872689 | 1.28125 | 0.684 | 1000 | 533.991 | 12 | 1110504491 | False |
| strategic_direction_pivot | outras etapas | completed | 0.120174 | 0.125 | 1.04 | 774 | 6440.661 | 12 | 1110504491 | False |
| integrated_correlation | agregação/SQLite | completed | 291.109926 | 262.609375 | 0.902 | 2007 | 6.894 | 20 | 1111521817 | False |
| decision_context_audit | SQLite/contexto | completed | 21.190143 | 15.609375 | 0.737 | 725 | 34.214 | 12 | 803883 | False |
| action_evaluator_decisions | correlação de identidade | completed | 94.629241 | 83.203125 | 0.879 | 725 | 7.661 | 19 | 1821209 | False |
| end_to_end_decision_trace | agregação multi-stream | completed | 255.50334 | 229.3125 | 0.897 | 725 | 2.838 | 21 | 1111602495 | False |
| planner_controller_coverage | cobertura/SQLite | completed | 17.957792 | 17.3125 | 0.964 | 725 | 40.372 | 21 | 1111602495 | False |
| economic_controller_decisions | agregação econômica | completed | 3.709597 | 3.40625 | 0.918 | 1725 | 465.01 | 20 | 1111521817 | False |
| strategic_planner_decisions | agregação estratégica | completed | 3.465567 | 3.359375 | 0.969 | 1725 | 497.754 | 20 | 1111521817 | False |
| artifact_coverage | filesystem/SQLite | completed | 133.444514 | 123.078125 | 0.922 | 6400 | 47.96 | 31 | 1111720694 | False |
| markdown_consolidation | Markdown/agregação | completed | 58.450485 | 49.84375 | 0.853 | 59 | 1.009 | 0 | 0 | — |
| markdown_persistence | Markdown/filesystem | completed | 0.747656 | 0.390625 | 0.522 | 60 | 80.251 | 0 | 0 | — |

## Etapas mais custosas

| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |
|---|---:|---:|---:|
| integrated_correlation (agregação/SQLite) | 291.109926 | 20 | 1111521817 |
| end_to_end_decision_trace (agregação multi-stream) | 255.50334 | 21 | 1111602495 |
| artifact_coverage (filesystem/SQLite) | 133.444514 | 31 | 1111720694 |
| player_logs (parsing/serialização) | 124.134798 | 19 | 1821209 |
| action_evaluator_decisions (correlação de identidade) | 94.629241 | 19 | 1821209 |

## Maiores footprints de entrada

| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |
|---|---:|---:|---:|
| artifact_coverage | 31 | 1111720694 | 133.444514 |
| end_to_end_decision_trace | 21 | 1111602495 | 255.50334 |
| planner_controller_coverage | 21 | 1111602495 | 17.957792 |
| integrated_correlation | 20 | 1111521817 | 291.109926 |
| economic_controller_decisions | 20 | 1111521817 | 3.709597 |

## Perfil de processamento por log de jogador

| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |
|---|---:|---:|---:|---:|
| 8 | 21.029538 | 461 | 21.922 | 1109845191 |
| 6 | 20.859806 | 454 | 21.764 | 1109876155 |
| 3 | 16.591505 | 462 | 27.846 | 1109826727 |
| 2 | 15.837282 | 452 | 28.54 | 1109839900 |
| 4 | 13.935049 | 470 | 33.728 | 1109803598 |
| 1 | 12.825646 | 458 | 35.71 | 1109831738 |
| 5 | 12.063429 | 454 | 37.634 | 1109799517 |
| 7 | 10.924168 | 454 | 41.559 | 1109799364 |

## Interpretação

- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.
- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.
- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.
- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.
- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.
- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.
- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.
- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.
