# Issue #824 — revisão de seleção de estratégia e fronteiras

## Escopo e fonte

Revisão read-only da sessão `viewer/sessions/match-20261222-201326-6b106837`, do export offline de logits e do contrato de rollout hierárquico. Não executar treino, partida Viewer ou benchmark.

## Evidência confirmada na sessão

- 684 decisões/boundaries estratégicas reportadas e 112 mudanças efetivas de estratégia.
- Estratégias ativas observadas: `EMERGENCY_INVESTMENT=307`, `PRESERVE_LOSS_STREAK=173`, `PRESERVE_WIN_STREAK=205`.
- `ACCUMULATE_RESOURCES` e `STABILIZE_BOARD` não aparecem na distribuição observada. Isso prova ausência de seleção na partida, não colapso, máscara inválida ou preferência baixa.
- O export de logits da sessão marca estratégia como `evidence_status=not_persisted` em 685 contextos. Logits, probabilidades e máscara estratégicos não foram gravados no SQLite histórico; não é válido reconstruí-los com o checkpoint atual.
- O export mantém `selected_id`, `selected_name`, `decision_valid` e `boundary_reason` onde o registro de estratégia existe, mas esses campos não substituem a distribuição de comportamento no instante da decisão.
- A contagem 112 switches coincide com 112 itens anteriormente classificados como inválidos/incompletos. Essa coincidência sugere que o agregador pode estar tratando mudança de estratégia como inválida por definição, mas a origem dessa classificação ainda precisa ser localizada e provada antes de corrigir o relatório.

## Contrato de implementação revisado

- O catálogo canônico `STRATEGY_CHOICES` possui cinco opções, na ordem: `PRESERVE_WIN_STREAK`, `ACCUMULATE_RESOURCES`, `EMERGENCY_INVESTMENT`, `PRESERVE_LOSS_STREAK`, `STABILIZE_BOARD`.
- O Viewer abre uma decisão estratégica apenas quando `compute_strategy_decision_boundary` marca uma fronteira válida; a máscara é preenchida com `True` para todas as cinco escolhas. O head amostra/seleciona a estratégia, e `apply_strategy_decision` conserva a estratégia anterior em linhas comuns.
- A troca efetiva é calculada separadamente como `decision_valid & previous_strategies.ne(active_strategies)`. Uma fronteira válida que seleciona a mesma estratégia é uma decisão de manutenção, não um switch inválido.
- Rollout usa `UNKNOWN_STRATEGY=-1` em linhas sem decisão estratégica. Estratégia selecionada, logprob e máscara são eventos esparsos; estratégia ativa e contexto são mantidos por transição. A validade da decisão estratégica deve ser avaliada por seus campos e identidade, não por exigir uma troca de label.
- `Evaluator`/`EconomicController` continuam shadow/comparison-only; nenhum deles pode fornecer a estratégia selecionada, target, máscara, reward ou input ao PPO.

## Diagnóstico e limite da conclusão

Não há evidência suficiente para afirmar colapso real da policy nem para concluir que as cinco opções foram igualmente acessíveis no match histórico. A implementação atual expõe máscara all-true no Viewer e o contrato de catálogo Python/native, mas o registro histórico não tem logits/masks estratégicos para validar a acessibilidade efetiva e a preferência do comportamento usado naquela partida.

A classificação dos 112 casos deve ser reconciliada como:
1. fronteira válida + seleção persistida;
2. fronteira válida + estratégia mantida (sem switch);
3. switch válido com identidade anterior/ativa consistente;
4. seleção inválida (id fora do catálogo, máscara não permitindo o índice, ou payload inconsistente);
5. evidência ausente/incompleta (não tratar como inválida nem imputar logits).

Sem dados históricos suficientes, os casos não podem ser retroativamente promovidos a 4 ou descartados como erro.

## Validação futura

- Testes devem garantir que os cinco índices mapeiam para o catálogo estável, todos são amostráveis quando a máscara all-true é aplicada, e uma máscara que exclui a seleção falha.
- Testar fronteira inicial, fronteira sem troca, troca efetiva, estratégia desconhecida, reset por identidade do jogador/episódio e persistência dos ids/names.
- O export offline deve preservar `not_persisted` quando logits/masks faltam e não inferir distribuição a partir de `selected_name`.
- Para nova sessão, capturar logits pré-máscara, logits mascarados, probabilidades, máscara, selected id/name, previous id, boundary reason e identidade exata; então separar impossibilidade por máscara de baixa probabilidade e validar os 112 casos com fonte nativa.

## Decisão

A evidência histórica aponta para **limitação de observabilidade e possível classificação incorreta no relatório**, não para defeito comprovado no head estratégico. Não forçar distribuição uniforme, alternância ou estratégia por heurística. Não alterar pesos, rewards, máscaras ou seleção do PPO nesta revisão.
