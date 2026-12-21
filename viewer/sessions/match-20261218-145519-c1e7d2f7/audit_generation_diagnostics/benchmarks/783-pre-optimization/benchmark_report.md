# Viewer audit benchmark — pré-otimizações direcionadas (#783)

## Identificação

- Sessão: `viewer/sessions/match-20261218-145519-c1e7d2f7`
- Plataforma: Windows 10 (build 26200)
- Python: 3.11.9
- Interpretador: `.venv\\Scripts\\python.exe`
- Resultado do subprocesso: `exit_code = 0`
- Duração medida: **925.665 s** (15 min 25.665 s)
- Arquivos de saída: **65**
- Volume de saída: **336,105,707 bytes** (aprox. 320.5 MiB)
- Operações de registros por estágio: **20,825**
- Throughput agregado: **22.497 operações/s**
- Pico RSS do processo: indisponível
- Pico RSS pela telemetria: **1,653,313,536 bytes** (aprox. 1.54 GiB)
- Telemetria: completa

## Comparação com o trace histórico

| Indicador | Baseline histórico | Execução medida | Variação |
|---|---:|---:|---:|
| Duração total | 976.286 s | 925.665 s | -5.185% |

**Limitação da comparação:** o tempo total histórico inclui staging/publicação do Viewer, enquanto esta medição executa o subprocesso de auditoria. Portanto, a variação total é aproximada; as comparações por estágio disponível são mais úteis. O trace histórico não contém RSS nem throughput comparáveis.

## Duração por estágio

| Estágio | Duração atual | Baseline | Variação |
|---|---:|---:|---:|
| player_logs | 138.634 s | — | — |
| issue_deduplication | 0.021 s | 0.022 s | -2.594% |
| composition_diagnostics | 1.693 s | — | — |
| strategic_direction_pivot | 0.179 s | — | — |
| integrated_correlation | 182.803 s | 200.716 s | -8.924% |
| decision_context_audit | 18.324 s | 19.657 s | -6.782% |
| action_evaluator_decisions | 56.392 s | 66.682 s | -15.432% |
| end_to_end_decision_trace | 125.604 s | 143.985 s | -12.766% |
| planner_controller_coverage | 11.880 s | — | — |
| economic_controller_decisions | 3.329 s | — | — |
| strategic_planner_decisions | 2.994 s | 2.951 s | +1.457% |
| artifact_coverage | 147.041 s | 127.592 s | **+15.243%** |
| markdown_consolidation | 33.596 s | — | — |
| markdown_persistence | 0.393 s | — | — |
| execution_status_publication | 0.021 s | — | — |
| temporary_store_cleanup | 0.811 s | 0.430 s | +88.583% |

## Interpretação

- As etapas `integrated_correlation`, `end_to_end_decision_trace` e `action_evaluator_decisions` ficaram mais rápidas em relação ao trace histórico.
- `artifact_coverage` foi a regressão de maior impacto entre os estágios comparáveis: +15.243%, equivalente a aproximadamente 19.45 s.
- `player_logs` consumiu 138.634 s e também foi identificado como alvo de investigação.
- A maior parte das etapas caras apresentou CPU/wall próxima de 0.9, indicando processamento predominantemente ocupado.
- O pico RSS direto não foi disponibilizado; o valor de 1.54 GiB vem da telemetria e não deve ser apresentado como medição direta do processo.

## Contexto e próximo passo

Esta medição de 925.665 s é a **referência imediatamente anterior às otimizações direcionadas** de `artifact_coverage` e `player_logs`. Ela não demonstra o resultado dessas otimizações. A nova execução deve usar a mesma sessão e ambiente para verificar se houve redução dos dois hotspots, sem perda de cobertura, identidade nativa, ordenação ou eventos estruturados.

O JSON bruto e os 65 artefatos gerados não são replicados neste commit; este relatório preserva os resultados relevantes sem adicionar o volume completo de saída da auditoria ao repositório.
