# Issue #652 — auditoria inicial do PPO estratégico e memória temporal

**Status:** Fase 0 — auditoria de arquitetura e evidências  
**Branch de referência:** `new-arquiteture`  
**Commit auditado:** `ce662349cf9dbbe2f1c798533a2482eb9bb69043`  
**Sessão Viewer mais recente disponível no branch:** `match-20261205-160931-093b9d5a`  
**Match ID:** `093b9d5a-53fb-42fa-bbcc-d262c01aa908`  
**Checkpoint SHA-256:** `a523f13cb8d7bc171f12793621c052822095eb7a32f9140562941b88c1cd6cff`

## 1. Conclusão executiva

A arquitetura atual já possui uma camada nativa de planejamento estratégico e memória determinística por jogador, mas **o PPO ainda não possui memória temporal aprendida nem um estado interno de intenção**.

Hoje existem três coisas diferentes que não devem ser confundidas:

1. **Strategic Planner nativo:** heurístico/determinístico, mantido no Engine por jogador e usado para descoberta/direção/pivot. Não é uma memória aprendida pela policy.
2. **Observação factual semantic-v8:** fornece estado econômico, unidades, loja, itens e sinais factuais do dono estratégico. As recomendações finais do Planner/Evaluator não fazem parte da entrada do PPO.
3. **PPO:** policy feed-forward, que decide com o estado semântico da decisão atual. O Rollout calcula GAE temporal, mas embaralha transições individuais para o treino e não preserva sequências para BPTT.

Portanto, a hipótese central da issue é tecnicamente plausível: o PPO recebe muitos fatos de cada decisão, mas não aprende diretamente a manter uma intenção própria ao longo de várias decisões. Ainda não é possível atribuir os comportamentos observados a uma única causa; a auditoria recente também apresenta lacunas importantes de correlação entre Planner, semantic carrier e ações.

**Decisão da Fase 0:** propor PPO recorrente com memória latente aprendida e uma representação latente de intenção, condicionado exclusivamente a fatos do ambiente. Não ativar rewards novos nesta fase. A proposta está detalhada em `docs/architecture/adr/0001-recurrent-ppo-strategic-memory.md`.

## 2. Evidência da sessão mais recente

A sessão foi concluída normalmente pelo Engine, com 45 rounds, etapa 7 e último step 177.

| Métrica | Valor observado |
|---|---:|
| Decisões estruturadas | 725 |
| Contextos de decisão correlacionados | 688 |
| Pares ação/contexto com identidade exata | 613 |
| Ações sem referência de contexto exata | 104 |
| Registros nativos de composição/Planner | 1.469 |
| Avaliações do Planner correlacionadas por identidade exata | 406 |
| Registros no pacote de artefatos | 6.861 |
| Partições | 250 |
| Payload total | 518.517.670 bytes |
| Partições órfãs | 0 |

Os logs individuais de jogador e o stream de composição não registraram duplicações nem inversões de sequência; o manifesto também não apontou partições órfãs. Isso dá uma base útil para investigar a sessão, mas não resolve as lacunas de correlação semântica.

### 2.1 Divergência entre relatórios de auditoria

Há uma inconsistência que precisa ser preservada como achado, e não mascarada:

- O relatório isolado do Strategic Planner preserva 1.469 avaliações como `available`, com 406 correlações exatas.
- A auditoria Planner/Controller por decisão classifica os 688 contextos como `not_evaluated`, com `composition_record_unmatched` em todos eles.
- O índice integrado registra 1.469 schemas incompatíveis, apesar de conseguir ler os registros e não reportar erros de parsing.
- A trilha de entrega semântica classifica como não observáveis, nos 688 contextos, composição ativa/core units, qualidade/posicionamento do board, lineup e prioridades/oportunidade.

Esses relatórios não podem ser somados nem interpretados como se fossem uma única contagem. A divergência sugere incompatibilidade de schema/chave de composição ou diferença entre os caminhos de correlação. Antes de usar esses números para definir reward ou arquitetura final, precisamos reconciliar a identidade exata entre:

`engine_instance_id + episode_id + player_id + player_decision_sequence + strategic_context_sequence + semantic contract/hash`.

### 2.2 Sinal estratégico da sessão

O relatório nativo do Planner mostra avaliações disponíveis ao longo da partida, mas muitas aparecem como `initial_direction_selected` enquanto a identidade da composição continua `@0`/versão indisponível e a direção ativa não está estabelecida.

Isso é um indício de que propostas de direção estão sendo produzidas, mas não prova que uma composição canônica tenha sido publicada, consumida pelo PPO ou mantida como objetivo ativo. O próximo passo da auditoria precisa separar explicitamente:

- hipótese de direção produzida;
- compromisso interno do Planner;
- composição canônica publicada;
- features factuais entregues ao PPO;
- intenção latente que o PPO eventualmente aprenderá;
- ação escolhida e consequência observada.

A auditoria atual também mostra muitos movimentos de board e compras de XP, mas não há evidência suficiente para concluir que uma ação isolada seja errada ou que o Planner devesse ser imitado.

### 2.3 Evidência direta do sintoma de ouro/nível alto e board fraco

O relatório comportamental da mesma sessão confirma que o padrão descrito na issue ocorreu de forma explícita. Exemplos representativos registrados pelo Viewer:

| Jogador | Round/step | HP | Ouro | Nível | Unidades no board | Ações no match |
|---|---|---:|---:|---:|---:|---|
| 1 | 6-5 / 153 | 3 | 286 | 7 | 2 | 1 BUY, 9 BUY_XP, 66 MOVE_BOARD |
| 2 | 5-1 / 122 | 4 | 226 | 7 | 1 | 0 BUY, 6 BUY_XP, 50 MOVE_BOARD |
| 3 | 7-6 / 176 | 56 | 348 | 8 | 2 | 1 BUY, 21 BUY_XP, 70 MOVE_BOARD |
| 4 | 6-6 / 156 | 10 | 230 | 8 | 1 | 0 BUY, 19 BUY_XP, 59 MOVE_BOARD |
| 5 | 5-5 / 133 | 9 | 191 | 7 | 1 | 0 BUY, 14 BUY_XP, 51 MOVE_BOARD |
| 6 | 5-2 / 125 | 7 | 189 | 7 | 1 | 0 BUY, 9 BUY_XP, 49 MOVE_BOARD |
| 7 | 7-6 / 176 | 18 | 342 | 9 | 2 | 1 BUY, 28 BUY_XP, 65 MOVE_BOARD |
| 8 | 6-2 / 145 | 13 | 219 | 8 | 1 | 0 BUY, 17 BUY_XP, 53 MOVE_BOARD |

No conjunto de 725 ações, o resumo comportamental registra 463 `MOVE_BOARD`, 123 `BUY_XP` e apenas 3 `BUY`. Os oito jogadores aparecem com estratégia `UNKNOWN` em todas as decisões resumidas. O campo “recompensa média registrada” do relatório comportamental aparece como 0.0 por jogador; isso não deve ser confundido com reward total, pois os canais de combate e colocação são reportados separadamente.

**Interpretação:** a ocorrência do sintoma está confirmada. Ainda não está confirmada a causa. O fato de o jogador ter 1–2 unidades no board não prova que a compra estava legalmente disponível: a loja pode estar vazia, o banco pode estar cheio ou não haver ouro suficiente para a oferta. Também não prova que a ação BUY selecionada teria sido executada com sucesso. Precisamos auditar a máscara e a transição no mesmo snapshot de cada exemplo antes de atribuir a falha ao planejador, à policy ou ao reward.

## 3. Fluxo atual de dados

```mermaid
flowchart TD
    E[Engine: estado factual e eventos] --> S[Strategic Owner / Composition Intelligence]
    S --> F[Semantic State v8: fatos e features]
    S --> D[Diagnósticos shadow do Planner / Evaluator]
    F --> P[Policy PPO feed-forward]
    P --> A[Ação PPO]
    A --> E
    E --> R[Rewards nativos]
    R --> B[Rollout Buffer]
    B --> G[GAE por jogador]
    G --> U[PPO update com transições embaralhadas]
    D --> V[Viewer / auditoria offline]
    F --> V
```

O fluxo não contém uma memória recorrente aprendida entre a policy e a próxima decisão. O histórico de eventos/identidades é mantido como proveniência e para auditoria; não é atualmente um estado oculto treinável do ator.

## 4. Auditoria do código atual

### 4.1 Policy PPO — sem memória recorrente

Em `policy.py`:

- `TFTPolicy.encode` constrói um latent a partir da CNN do board e do semantic-state v8.
- O latent segue para as cabeças de ação e value.
- A API de inferência recebe observação, masks e semantic state; não recebe nem devolve hidden state.
- Não há `GRU`, `LSTM`, estado recorrente, reset mask ou identidade temporal na policy.

**Conclusão:** duas decisões com o mesmo input atual e mesmas masks são processadas sem acesso direto ao histórico anterior, a menos que algum fato histórico já esteja materializado na observação atual.

### 4.2 Rollout e Trainer — temporalidade para GAE, não para BPTT

Em `rollout.py`:

- O buffer guarda observação, ação, logprob, reward, done, value, masks, semantic state e proveniência nativa.
- `compute_returns_and_advantages` calcula GAE separadamente por agente e respeita `dones` e validade da trajetória.
- `get_batches` achata `[time, agent]`, aplica uma permutação aleatória e gera minibatches de transições individuais.
- Não há armazenamento de hidden state, início de sequência, chunks temporais ou reconstrução de estado recorrente.

Em `trainer.py`:

- A policy é chamada por decisão sem estado recorrente.
- O rollout é reiniciado a cada update, enquanto o Engine pode continuar sua partida entre updates.
- O bootstrap usa o próximo carrier nativo correlacionado.

**Conclusão:** a temporalidade do retorno existe; a temporalidade da representação aprendida ainda não existe. Apenas adicionar uma GRU à policy sem mudar Rollout/Trainer seria incorreto: o minibatch atual quebraria a ordem necessária para BPTT.

### 4.3 Memória nativa atual — determinística, não aprendida

Em `cpp/src/lobby/TftEngine.cpp` e `cpp/include/strategy`:

- Há um `StrategicCommitment` por jogador, com direção, round de seleção/revisão, confiança e candidato de pivot.
- `StrategicPlanner` escolhe/avalia direções a partir de evidências nativas e aplica thresholds/histerese.
- `UnifiedStrategicStateMachine` mantém histórico de descoberta e ciclo de pivot.
- A máquina e o commitment são resetados quando o Engine inicia um novo episódio.
- Os resultados de recomendação continuam shadow/diagnósticos; a policy não recebe a recomendação final como ação-alvo.

**Conclusão:** existe persistência de estado estratégico no Engine durante uma partida, mas ela é uma heurística externa. Ela não equivale à memória própria aprendida do PPO pedida pela issue.

### 4.4 Fronteira de informação e risco de vazamento

`native_ppo_input.py` documenta que o carrier contém fatos nativos (economia, board, bench, shop, itens, ownership, direção/pivot, prioridades e oportunidades) e exclui recomendações e ações selecionadas pelo Evaluator.

`semantic_observation.py` exclui explicitamente StrategyInfo legado, recomendações, scores/confianças e metadata do Evaluator.

**Conclusão:** manter essa fronteira é requisito arquitetural. A memória nova do PPO só poderá ser atualizada por fatos do Engine, histórico das próprias ações do PPO e consequências observadas. Não usar plano, ranking, score final ou ação recomendada do Evaluator como input, target, reward ou supervisão.

### 4.7 Máscaras, execução e atualização PPO

- `ActionMaskEngine::generate_masks` habilita BUY somente quando existe espaço no banco, uma oferta real na loja e ouro suficiente para aquela oferta.
- BUY_XP é habilitado quando o jogador ainda não atingiu o nível máximo e pode pagar o custo de XP. A máscara não o bloqueia apenas porque o board está fraco.
- `trainer._audit_selected_action_masks` verifica se a ação escolhida respeitou a máscara, mas os agregados atuais não medem, por jogador/decisão, quantas oportunidades de BUY estavam disponíveis nem a probabilidade atribuída à cabeça BUY.
- O Engine produz `ActionOutcomeEvent` com `mask_permitted`, `preflight_accepted`, `handler_applied`, `execution_status`, deltas de ouro/XP/nível e UUIDs afetados. O wrapper valida identidade e sequência desses eventos.
- O caminho de execução não transforma BUY em uma ação diferente silenciosamente: o preflight é validado e o evento registra se o handler aplicou ou não a compra. Ainda falta cruzar esses eventos com os exemplos tardios acima.
- O PPO normaliza advantages globalmente sobre as transições elegíveis do rollout, usa policy/value clipping, entropy coefficient agendado, early-stop por target-KL e gradient clipping. Não há evidência estática suficiente de que esses mecanismos sejam a causa do sintoma; os valores reais de KL, entropy, clip fraction, optimizer steps e grad norm do update que gerou o checkpoint precisam ser correlacionados.
- Como o action reward é neutro, a policy aprende a diferença entre BUY_XP e BUY principalmente por consequências posteriores de combate/colocação. Isso é um sinal de reward esparso, mas não justifica adicionar shaping antes de confirmar disponibilidade de BUY, estado do banco, execução e alinhamento temporal.

### 4.5 Rewards efetivamente consumidos

`reward_contract.py` define o contrato atual v1:

- `action_rewards` são neutros;
- o reward total é validado como soma de action + combat + placement;
- combate e colocação terminal são os canais de resultado efetivamente usados;
- o ledger evita duplicação de reward de combate/colocação.

**Conclusão:** não há atualmente um reward estratégico denso validado no contrato PPO. Isso pode reduzir o sinal de aprendizado intermediário, mas não prova que reward shaping seja a primeira correção. As issues de reward devem continuar subordinadas à auditoria de causalidade, identidade e duplicação.

### 4.6 Checkpoint e retomada

`checkpoint_contract.py` registra que o resume recria um lobby nativo no limite de update e que o estado interno do Engine no meio do episódio não é serializado.

O checkpoint já trata lineage, optimizer/scheduler e RNG, mas não possui contrato de memória recorrente do PPO nem estado de planner aprendido.

**Conclusão:** a futura memória deve sobreviver entre rollouts durante treino contínuo. Em uma retomada que reinicia o Engine, a memória precisa ser reinicializada de forma explícita, ou o projeto terá de serializar também o estado do ambiente; nunca associar hidden state antigo a um episódio recém-criado.

## 5. Matriz de evidências e hipóteses

| ID | Hipótese / achado | Evidência | Confiança | Como refutar ou confirmar |
|---|---|---|---|---|
| E1 | PPO não mantém memória temporal aprendida | Policy feed-forward; nenhuma API/estado GRU/LSTM | Alta | Teste de arquitetura e inspeção do grafo de inferência |
| E2 | O treino atual não preserva sequências para BPTT | Rollout achata e embaralha transições individuais | Alta | Teste do sampler e da ordem temporal |
| E3 | A memória estratégica existente é heurística externa | `StrategicCommitment` e máquina nativa determinística por jogador | Alta | Testes nativos e ciclo de reset |
| E4 | O reward atual é majoritariamente de resultado | Reward v1 mantém action neutral e usa combate/placement | Alta | Validação dos carriers reais de reward |
| E5 | A auditoria de Planner/semantic delivery tem lacunas de join/schema | 1.469 avaliações nativas versus 688 contextos sem composition match; 1.469 schemas incompatíveis | Alta para a inconsistência; baixa para a causa | Reexecutar join por identidade completa e schema versionado |
| E6 | Propostas de direção podem não estar virando composição ativa | `initial_direction_selected` recorrente com composition `@0`/versão indisponível | Média | Rastrear promoção no ActiveCompositionManager por jogador/round |
| E7 | Retomada de checkpoint reinicia o Engine | Contrato de resume explicita fresh lobby e ausência de engine state | Alta | Teste de checkpoint/resume com identidade do episódio |
| E8 | O sintoma de board fraco com ouro/nível alto ocorreu na sessão auditada | Exemplos dos oito jogadores com 1–2 unidades e 189–348 de ouro, níveis 7–9 e HP baixo | Alta para a ocorrência; baixa para a causa | Correlacionar máscaras, ofertas, banco, distribuição PPO e ActionOutcomeEvent no mesmo snapshot |
| E9 | BUY pode estar indisponível mesmo com ouro alto | Máscara exige banco livre, oferta válida e ouro suficiente | Alta para a regra; desconhecida para cada exemplo | Reconstruir shop_mask/type_mask e bench occupancy nas decisões listadas |
| E10 | A policy pode estar preferindo BUY_XP/MOVE_BOARD quando BUY está disponível | 123 BUY_XP, 463 MOVE_BOARD e 3 BUY no resumo de 725 ações | Alta para as contagens; média para interpretação | Comparar distribuição/probabilidade por cabeça com disponibilidade da máscara |

## 6. Arquitetura proposta para a Fase 1

A proposta é um **PPO recorrente com estado latente estratégico aprendido**, detalhado no ADR 0001:

1. Encoder factual atual continua responsável por semantic-v8.
2. Uma GRU por jogador atualiza o estado oculto usando a representação factual e o histórico implícito.
3. Uma cabeça latente produz uma representação de intenção contínua, sem nomes fixos de composição ou rótulos do Evaluator.
4. A policy de baixo nível continua escolhendo ações concretas sujeitas às action masks do Engine.
5. Um gate aprendido controla persistência/atualização da intenção; mudança de estado factual pode induzir replanejamento.
6. O PPO treina em sequências contíguas por jogador, com BPTT e reset explícito em terminal/truncamento.
7. A memória é isolada por `engine_instance_id + episode_id + player_id`; nunca compartilhada entre jogadores ou lobbies.
8. A intenção e seu diagnóstico são serializados sob contrato versionado, mas não substituem a action policy.

A escolha por GRU é inicial e pragmática: adiciona memória temporal com menos complexidade operacional que um Transformer, e pode ser validada com ablação. Não é uma decisão irreversível; o experimento deverá comparar feed-forward, GRU sem intent head e GRU com intent head.

## 7. Plano de validação antes de ativar comportamento

### Auditoria adicional obrigatória

- Reconstruir a disponibilidade de BUY, bench occupancy, ofertas da loja e distribuição PPO para os oito exemplos da seção 2.3; distinguir máscara desabilitada de escolha da policy.
- Correlacionar `ActionOutcomeEvent` e eventos de compra/XP por identidade de decisão para separar ação selecionada, preflight, execução e consequência.
- Reconciliar os relatórios de Planner/Controller com os 688 contextos PPO usando identidade completa e versão de schema.
- Explicar por que os registros nativos do Planner repetem `initial_direction_selected` sem composição ativa confirmada.
- Medir quais features estratégicas realmente chegam ao semantic carrier em cada decisão, sem confundir disponibilidade no contrato com disponibilidade no dado.
- Validar a fronteira contra qualquer campo decisório do Evaluator em observation, rollout, reward, loss e checkpoint.
- Documentar os resets do estado nativo por episódio, auto-reset de lobby, eliminação individual e truncamento de rollout.

### Experimentos

1. Baseline feed-forward atual.
2. GRU com memória, sem intenção explícita.
3. GRU com intenção latente e gate de persistência.
4. Ablações do intent head e do gate.

Controlar checkpoint inicial, seeds, configuração, contratos e partidas comparáveis. Medir colocação, combate, evolução do board, conversão econômica, consistência de direção, pivots justificados, ciclos improdutivos, diversidade de ações e estabilidade de PPO. Divergência do Evaluator não é métrica de erro.

## 8. O que não será alterado nesta Fase 0

- Não copiar recomendação, plano ou score do Evaluator para o PPO.
- Não ativar reward shaping legado ou novo sem validação causal.
- Não adicionar uma GRU sem mudar sampler, Rollout e Trainer para sequências.
- Não serializar um hidden state sem definir identidade, reset, truncamento e resume.
- Não interpretar `not_observable` como zero ou como prova de que o produtor não foi executado.
- Não usar `main` como arquitetura-alvo.

## 9. Próxima etapa

Com a auditoria de arquitetura concluída, a próxima implementação deve começar pelo contrato temporal e pelo sampler sequencial do Rollout, mantendo o caminho feed-forward como baseline. Em paralelo, a divergência de correlação Planner/semantic carrier precisa ser corrigida antes de usar cobertura estratégica como evidência de aprendizado.

