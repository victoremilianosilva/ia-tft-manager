# Auditoria de qualidade da partida

Relatório principal consolidado. Os capítulos abaixo preservam integralmente o conteúdo dos relatórios de origem; nenhum dado é resumido ou descartado.

## Fontes canônicas para comparação por decisão

- [Índice integrado da sessão](audit_sessao_integrado.md): identidade, produtores e comparação observacional PPO.
- [Action Evaluator por decisão PPO](audit_action_evaluator_por_decisao.md): baseline/contextual separados da comparação PPO/contextual e cobertura de candidatos.
- [Comparação contextual PPO × Evaluator](audit_comparacao_contextual_ppo_evaluator.md): alinhamento de estado, conjuntos de ações legais, divergências e resultados ex-post sem causalidade.
- [Reconciliação de métricas](audit_reconciliacao_metricas.md): escopo de sequências, pareamento, identidades e disponibilidade do Evaluator.
- [Resultado final da sessão](audit_resultado_sessao.md): último snapshot por jogador, eliminação, HP, colocação e alive_player_ids.
- [Proveniência do treinamento](audit_proveniencia_treinamento.md): checkpoint, manifests e identidade Git da origem.
- [Performance da auditoria](audit_performance.md): duração, throughput, entradas e pico de memória por etapa.
- [Strategic Planner por decisão](audit_strategic_planner.md): payload nativo e correlação por identidade do jogador.
- [Economic Controller por decisão](audit_economia.md): postura, evidência e execução nativa.

Os capítulos históricos preservam análises agregadas e diagnósticos anteriores. Quando houver diferença de métricas, os relatórios canônicos por decisão e seus contratos de identidade prevalecem; contagens legadas não devem ser somadas nem tratadas como comparação ação-a-ação.

## Índice

- [Audit Acoes](audit_qualidade_partida_capitulo_001.md)
- [Audit Action Evaluator Por Decisao](audit_qualidade_partida_capitulo_002.md)
- [Audit Buy Xp](audit_qualidade_partida_capitulo_003.md)
- [Audit Cobertura Artefatos — parte 1](audit_qualidade_partida_capitulo_004.md)
- [Audit Cobertura Artefatos — parte 2](audit_qualidade_partida_capitulo_005.md)
- [Audit Cobertura Artefatos — parte 3](audit_qualidade_partida_capitulo_006.md)
- [Audit Cobertura Artefatos — parte 4](audit_qualidade_partida_capitulo_007.md)
- [Audit Comparacao Contextual Ppo Evaluator](audit_qualidade_partida_capitulo_008.md)
- [Audit Composition Intelligence — parte 1](audit_qualidade_partida_capitulo_009.md)
- [Audit Composition Intelligence — parte 2](audit_qualidade_partida_capitulo_010.md)
- [Audit Composition Intelligence — parte 3](audit_qualidade_partida_capitulo_011.md)
- [Audit Contexto Ia](audit_qualidade_partida_capitulo_012.md)
- [Audit Direcao Pivot — parte 1](audit_qualidade_partida_capitulo_013.md)
- [Audit Direcao Pivot — parte 2](audit_qualidade_partida_capitulo_014.md)
- [Audit Direcao Pivot — parte 3](audit_qualidade_partida_capitulo_015.md)
- [Audit Economia](audit_qualidade_partida_capitulo_016.md)
- [Audit Estrategia](audit_qualidade_partida_capitulo_017.md)
- [Audit Eventos Sessao](audit_qualidade_partida_capitulo_018.md)
- [Audit Hold](audit_qualidade_partida_capitulo_019.md)
- [Audit Ouro Excedente Ppo](audit_qualidade_partida_capitulo_020.md)
- [Audit Planner Controller Cobertura](audit_qualidade_partida_capitulo_021.md)
- [Audit Ppo](audit_qualidade_partida_capitulo_022.md)
- [Audit Proveniencia Treinamento](audit_qualidade_partida_capitulo_023.md)
- [Audit Reconciliacao Metricas](audit_qualidade_partida_capitulo_024.md)
- [Audit Relatorio Comportamental](audit_qualidade_partida_capitulo_025.md)
- [Audit Report Achados](audit_qualidade_partida_capitulo_026.md)
- [Audit Report Geral](audit_qualidade_partida_capitulo_027.md)
- [Audit Resultado Sessao](audit_qualidade_partida_capitulo_028.md)
- [Audit Resultados](audit_qualidade_partida_capitulo_029.md)
- [Audit Sessao Integrado](audit_qualidade_partida_capitulo_030.md)
- [Audit Strategic Planner](audit_qualidade_partida_capitulo_031.md)
- [Audit Trilha Decisao Ppo — parte 1](audit_qualidade_partida_capitulo_032.md)
- [Audit Trilha Decisao Ppo — parte 2](audit_qualidade_partida_capitulo_033.md)

## Integridade e escopo

- Relatórios de origem incorporados: 25.
- Capítulos gerados: 33.
- Comparações legadas entre evaluators e PPO não são apresentadas como auditoria principal.
- Índices diagnósticos estruturados permanecem no JSON interno da auditoria.
- Cada capítulo preserva o texto-fonte integralmente; se uma seção indivisível exceder o limite-alvo, ela não é truncada.
