# Revisão manual da auditoria PPO — 2026-12-30

> Documento escrito a partir da leitura direta dos arquivos brutos comitados. Não foi produzido pelo gerador automático de auditoria. As conclusões abaixo prevalecem sobre os resumos automáticos quando houver divergência.

## Fontes efetivamente inspecionadas

- `audit_exports/ppo_decision_logits.jsonl`: 453 registros de decisão, lidos e validados individualmente.
- `player_1_log.tft` até `player_8_log.tft`: oito logs brutos, cruzados por jogador e sequência disponível.
- O relatório automático original `audit_exports/ppo_decision_logits.md` e o manifesto original: lidos para identificar contradições; o primeiro foi removido desta revisão porque sua classificação de máscaras estava contaminada pelo catálogo obsoleto, e o manifesto foi substituído.
- `audit/audit_ouro_excedente_ppo.md`, `audit/audit_trilha_decisao_ppo.md`, `audit/audit_sessao_integrado.md` e `audit/audit_resultado_sessao.md`: lidos apenas para confrontar o que os relatórios afirmam com a evidência bruta.

A sessão não contém o SQLite original. Portanto, os 293 contextos que não entraram no JSONL filtrado não podem ser reclassificados individualmente nesta revisão. Não vou inventar seus motivos de exclusão.

## Validação matemática do JSONL

| Verificação | Resultado |
|---|---:|
| Linhas JSONL | 453 |
| Linhas parseadas | 453 |
| Largura de logits/máscara | 9 ações |
| Máscaras válidas | 453/453 |
| Ação selecionada legal | 453/453 |
| Seleção determinística igual ao argmax mascarado | 453/453 |
| Vetor completo de probabilidades de ação persistido | 0/453 |
| selected_probability da ação persistido | 453/453 |
| Erro máximo Softmax mascarado × selected_probability persistido | aproximadamente 4,91e-8 |
| Vetor completo de probabilidades da estratégia persistido | 453/453 |
| Erro máximo Softmax × vetor de estratégia persistido | aproximadamente 5,27e-8 |
| Decisões com evento de execução correlacionado | 311 |
| Decisões sem evento de execução correlacionado | 142 |
| Divergências entre ação selecionada e executada nos 311 pares exatos | 0 |

**Conclusão:** os 453 registros brutos exportados têm logits e máscaras de ação matematicamente coerentes. O vetor completo de probabilidades da ação não foi persistido; reconstruí-o por Softmax mascarado e comparei a probabilidade da ação escolhida com o valor persistido em cada linha. O vetor completo de probabilidades da cabeça de estratégia, por outro lado, está persistido e também confere com seu Softmax. As 142 decisões sem evento correlacionado são evidência indisponível, não prova de fallback, falha ou divergência de execução.

## Ações escolhidas pela PPO

| Ação escolhida | Decisões |
|---|---:|
| MOVE_BENCH | 194 |
| SELL | 100 |
| BUY | 90 |
| CRAFT_AND_EQUIP | 41 |
| EQUIP_FROM_INVENTORY | 21 |
| PASS | 7 |
| REROLL | 0 |
| BUY_XP | 0 |
| MOVE_BOARD | 0 |

No subconjunto exportado, REROLL e BUY_XP estavam legais em todos os 453 contextos, mas nunca foram selecionados. MOVE_BOARD também estava legal em todos os 453 e não foi selecionado.

Isso é um achado comportamental importante: a PPO não escolheu XP nem reroll em nenhuma das decisões exportadas, apesar de ambos estarem disponíveis. Não significa automaticamente que deveria tê-los escolhido; para concluir isso é necessário avaliar loja, nível-alvo, composição, HP, estágio e valor marginal da oportunidade em cada decisão.

### Probabilidades médias reconstruídas quando a ação estava legal

O vetor completo de probabilidades da cabeça de ação não está no JSONL; os valores desta tabela foram reconstruídos diretamente dos logits pós-máscara. A probabilidade da ação escolhida foi conferida contra o campo persistido `selected_probability`.

| Ação | Contextos legais | P(ação) média |
|---|---:|---:|
| EQUIP_FROM_INVENTORY | 27 | 36,72% |
| MOVE_BENCH | 375 | 20,55% |
| BUY | 437 | 17,98% |
| SELL | 375 | 17,23% |
| CRAFT_AND_EQUIP | 399 | 17,02% |
| PASS | 453 | 14,66% |
| BUY_XP | 453 | 7,70% |
| REROLL | 453 | 6,19% |
| MOVE_BOARD | 453 | 5,65% |

A probabilidade média da ação escolhida foi 23,84% (mínimo 16,36%; máximo 63,16%). Essas médias são condicionais à ação estar legal; não devem ser somadas entre si nem interpretadas como taxa de acerto.

## Ouro × HP: o padrão que merece investigação

- 358/453 decisões ocorreram com ouro >= 100.
- 159/453 ocorreram com ouro >= 200.
- 85/453 ocorreram com HP <= 20; todas essas 85 também tinham ouro >= 100.
- Nessas 85 decisões críticas, a PPO escolheu MOVE_BENCH 41 vezes, BUY 14, SELL 14, CRAFT_AND_EQUIP 9, PASS 4 e EQUIP_FROM_INVENTORY 3. BUY_XP e REROLL continuaram sem nenhuma seleção.

O caso mais expressivo é o Jogador 7, vencedor: teve 38 decisões com HP <= 20 entre os estágios 5–7, com ouro entre 217 e 359. Nessas decisões escolheu MOVE_BENCH 17 vezes, CRAFT_AND_EQUIP 7, SELL 4, BUY 4, EQUIP_FROM_INVENTORY 2 e PASS 4. Sua estratégia foi EMERGENCY_INVESTMENT em 23 decisões e PRESERVE_LOSS_STREAK em 15.

O Jogador 6 teve quatro decisões com HP <= 20 no estágio 7, com ouro entre 416 e 420; escolheu MOVE_BENCH três vezes e BUY uma vez. O Jogador 2 teve dez decisões nessa faixa crítica, com ouro entre 340 e 358.

**Leitura:** há um padrão consistente de não usar XP/reroll mesmo com HP baixo e muito ouro, mas o vencedor também manteve muito ouro e venceu. Portanto, a pergunta correta não é “por que não gastou tudo?”, e sim “em quais decisões existia uma compra de XP/reroll ou upgrade que melhoraria a força esperada do tabuleiro mais do que a ação escolhida?”. Isso exige cruzar a loja, unidades-alvo, nível, composição e resultado marginal por decisão; o saldo isolado não basta.

### Três decisões de estágio 7 conferidas diretamente

| Jogador / sequência | Estado | Estratégia | Ação escolhida | Alternativas relevantes | Execução |
|---|---|---|---|---|---|
| 2 / 125 | 355 ouro, 16 HP, nível 7 | PRESERVE_LOSS_STREAK | MOVE_BENCH (23,49%) | BUY 19,06%; EQUIP_FROM_INVENTORY 22,83%; REROLL 4,00%; BUY_XP 3,94% | MOVE_BENCH correlacionada e executada |
| 6 / 134 | 416 ouro, 16 HP, nível 7 | PRESERVE_WIN_STREAK | MOVE_BENCH (29,75%) | BUY 23,11%; REROLL 5,59%; BUY_XP 5,52% | Sem evento correlacionado |
| 7 / 134 | 359 ouro, 9 HP, nível 7 | PRESERVE_LOSS_STREAK | MOVE_BENCH (26,96%) | CRAFT_AND_EQUIP 18,73%; BUY 16,33%; BUY_XP 4,53%; REROLL 4,29% | Sem evento correlacionado |

Esses exemplos mostram a causa imediata da não utilização de XP/reroll nesses estados: embora legais, seus logits geram probabilidades bem menores que MOVE_BENCH. Nos dois últimos registros não existe evento correlacionado, então só posso afirmar qual ação a policy selecionou, não que ela foi executada. O Jogador 2 fornece um caso confirmado de execução.

## Estratégia ativa registrada nos logits

| Estratégia | Decisões |
|---|---:|
| EMERGENCY_INVESTMENT | 200 |
| PRESERVE_LOSS_STREAK | 117 |
| PRESERVE_WIN_STREAK | 130 |
| STABILIZE_BOARD | 6 |
| ACCUMULATE_RESOURCES | 0 |

A distribuição acima é a dos 453 registros exportados, não uma contagem inventada para os 746 contextos totais.

A proveniência da estratégia está completa em 453/453 registros; todos indicam `selected_at_boundary` e `decision_valid=true`. Os motivos de fronteira são `entity_or_trait_change` (272), `gold_investment_review` (141) e `native_plan_revision` (40). O vetor `strategy_context` persistido tem duas dimensões em todos os registros. O JSONL não expõe diretamente os valores nativos de `win_streak` e `loss_streak`; portanto, não consigo validar independentemente, só com os arquivos brutos comitados, as contagens do relatório automático que dizem que uma estratégia de sequência foi escolhida sem a sequência correspondente.

## Sequência por jogador

Os valores de ouro/HP abaixo são do **último contexto PPO exportado** de cada jogador, não do snapshot terminal.

| Jogador | Decisões | Último estágio | Ouro | HP | Nível |
|---|---:|---:|---:|---:|---:|
| 1 | 36 | 4 | 179 | 1 | 6 |
| 2 | 82 | 7 | 355 | 16 | 7 |
| 3 | 38 | 5 | 188 | 11 | 6 |
| 4 | 41 | 5 | 191 | 10 | 6 |
| 5 | 27 | 4 | 143 | 7 | 6 |
| 6 | 100 | 7 | 416 | 16 | 7 |
| 7 | 82 | 7 | 359 | 9 | 7 |
| 8 | 47 | 5 | 223 | 5 | 6 |

O resultado terminal registrado nos logs coloca o Jogador 7 em primeiro, com 9 HP, e o Jogador 6 em segundo. O Jogador 6 chegou ao último contexto PPO exportado com 416 de ouro e 16 HP; o vencedor também chegou ao último contexto exportado com um saldo alto (359). Portanto, não é correto concluir que saldo alto, isoladamente, causou a derrota. É necessário cruzar cada retenção com oportunidades reais de compra, XP, reroll, upgrade, composição e força do tabuleiro.

Ainda assim, a ausência completa de BUY_XP/REROLL selecionados, combinada com saldos altos nos contextos finais de estágio 7, justifica investigar se a política está subinvestindo em progressão. Isso é uma hipótese sustentada pelos padrões observados, não uma conclusão causal.

## Evidência dos logs de jogador

| Jogador | Linhas com `STRATEGY: None` | Menções a alerta `sem backline` |
|---|---:|---:|
| 1 | 108 | 20 |
| 2 | 126 | 4 |
| 3 | 110 | 17 |
| 4 | 110 | 17 |
| 5 | 105 | 23 |
| 6 | 134 | 2 |
| 7 | 127 | 0 |
| 8 | 113 | 14 |
| **Total** | **933** | **97** |

Os logs de jogador imprimem `STRATEGY: None` em 933 snapshots, enquanto o JSONL contém estratégia ativa identificável nas 453 decisões exportadas. Isso não prova ausência de estratégia na PPO: o texto do log está lendo `after_state.strategy_name`, que representa outro campo/projeção. O relatório não deve apresentar esse `None` como estratégia ativa da PPO.

Há 97 menções a alerta de ausência de backline em sete jogadores; o log do vencedor não contém essa menção. É uma associação observacional que merece inspeção de posicionamento por round, mas não prova que o alerta causou as colocações.

## Erros confirmados nos relatórios e na geração

1. **Catálogo de ações obsoleto no exportador.** O código validava vetores usando 7 ações, mas o contrato atual `tft.ppo-action.v1` tem 9. Os índices 7 e 8 são EQUIP_FROM_INVENTORY e CRAFT_AND_EQUIP. Isso fez vetores válidos de 9 posições serem classificados como inválidos.
2. **Classificação de exclusões contaminada.** O relatório atribui os 293 contextos não exportados a `action_mask_missing_or_invalid`. Essa classificação não é confiável enquanto o validador usa o tamanho antigo. Como o SQLite não foi comitado, não é possível reconstruir os 293 registros nesta revisão.
3. **Manifesto PPO desatualizado.** `ppo_export_manifest.md` afirma que o JSONL bruto é local/não versionado, mas o contrato de publicação do repositório permite versionar especificamente `audit_exports/ppo_decision_logits.jsonl`.
4. **Identidade zero-based exibida incorretamente.** O relatório final imprime `player_id=0` como “indisponível” por usar uma condição de truthiness. Zero é um ID válido; isso não invalida a reconciliação do Jogador 1.
5. **Metadado de vivos apresentado como estado terminal.** O índice integrado imprime a lista de IDs vivos declarada no metadado da sessão. O texto deve deixar claro que é um metadado de encerramento, não uma contagem independente de jogadores vivos.
6. **Consolidação redundante.** O índice `audit_qualidade_partida.md` e seus 33 capítulos replicam relatórios canônicos inteiros. Eles aumentam o volume sem criar evidência nova; a remoção desses duplicados é correta.

## Limitações que permanecem

- Os 293 contextos fora do JSONL não podem ser reclassificados sem o SQLite original.
- 142 das 453 decisões exportadas não têm evento de execução correlacionado; não atribuir ação executada nem fallback sem evidência.
- As probabilidades dizem respeito à distribuição da policy no momento da decisão; não medem qualidade da decisão nem resultado futuro.
- A ausência de XP/reroll selecionados e os saldos altos indicam um padrão a investigar, mas a oportunidade econômica precisa ser avaliada por decisão.
- Os alertas de backline não demonstram causalidade com colocação.
- A comparação com Evaluator permanece observacional e não transforma o Evaluator em professor/alvo da PPO.

## Próxima correção necessária

O exportador e o manifesto foram corrigidos no código desta revisão. A próxima geração, com o SQLite disponível localmente, deve confirmar que os 746 contextos são validados pelo contrato de 9 ações, separar claramente população total de população exportada e regenerar os relatórios. Até essa reexecução, não tratar as classificações antigas de máscara/exclusão como fatos.


## Intenções de composição × ações

O relatório de trilha correlaciona 5.970 observações de intenção a 436 decisões com identidade exata. Todas as 5.970 aparecem com `no_unit_delta_observed`, enquanto a classificação do evento de ação aparece como `policy_executed`.

Esses campos não são equivalentes: `policy_executed` significa que a ação PPO associada foi registrada como executada; não significa que a intenção individual (por exemplo, SEEK ou UPGRADE) foi realizada. Como nenhum delta de unidade foi observado nessas linhas, o relatório não comprova que as intenções foram concretizadas. A geração foi ajustada para explicar explicitamente essa distinção.


A palavra `consistent` na seção de reconciliação da estratégia do relatório de ouro valida apenas identidade e correspondência dos fatos nativos com a entrada semântica. Ela não quer dizer que a estratégia escolhida era economicamente adequada. Essa avaliação aparece separadamente nas classificações econômicas por decisão; o gerador foi ajustado para explicitar essa diferença.
