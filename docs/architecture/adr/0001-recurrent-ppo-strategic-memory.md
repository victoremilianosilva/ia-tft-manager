# ADR 0001 — PPO recorrente com memória estratégica latente

- **Status:** Proposta para Issue #652
- **Data:** 2026-12-06
- **Branch de referência:** `new-arquiteture`
- **Contexto:** auditoria inicial em `docs/audit/ppo-strategic-planner-phase-0.md`

## Contexto

A sessão mais recente confirma diretamente o sintoma operacional: em exemplos tardios, jogadores chegam a níveis 7–9 e mantêm 189–348 de ouro com apenas 1–2 unidades no board. O resumo das 725 ações registra 463 movimentos de board, 123 compras de XP e somente 3 compras. Isso confirma o comportamento, mas não a causa: BUY depende de oferta, espaço no banco e ouro. A Fase 1 deve começar auditando a disponibilidade da máscara e a distribuição PPO nos mesmos snapshots, antes de atribuir o problema à falta de memória.

A policy atual é feed-forward. O Rollout calcula GAE por jogador, mas achata e embaralha transições individuais nos minibatches. O Engine mantém um `StrategicCommitment` determinístico por jogador, mas esse commitment não é uma memória aprendida do PPO. O reward v1 é baseado em resultados de combate/colocação, com action reward neutro.

A sessão Viewer mais recente preserva 1.469 avaliações nativas do Planner, mas somente 406 correlações exatas com a trilha de decisão. A auditoria Planner/Controller por decisão não consegue casar os 688 contextos com registros de composição, e o índice integrado reporta incompatibilidade de schema. Portanto, a arquitetura deve evitar depender de recomendações do Planner/Evaluator e precisa de uma fronteira factual validada.

## Decisão proposta

Implementar um PPO recorrente com **memória latente por jogador**, usando GRU como primeira arquitetura a experimentar.

### Estado recorrente

- O encoder factual semantic-v8 continua produzindo a representação da decisão atual.
- A GRU atualiza um hidden state individual por jogador a partir da representação factual e do histórico interno.
- O hidden state não é compartilhado entre jogadores, lobbies ou episódios.
- Uma cabeça de intenção gera um vetor latente contínuo condicionado ao hidden state.
- A policy de baixo nível continua escolhendo as ações concretas e respeitando integralmente as action masks nativas.

O vetor de intenção não contém nomes fixos de composições, ações futuras obrigatórias, rankings ou scores do Evaluator. Ele é uma representação interna aprendida pelo PPO, sem supervisão de decisões externas.

### Persistência e replanejamento

- Um gate aprendido controla quando atualizar a intenção latente.
- O hidden state e a intenção evoluem a cada decisão; o gate pode preservar o objetivo latente quando o contexto continua compatível ou atualizá-lo quando os fatos mudam.
- Os diagnósticos devem registrar apenas estado latente, mudanças e fatos que as acompanharam. Não atribuir semântica textual a dimensões latentes sem validação.
- A identidade temporal é composta por `engine_instance_id`, `episode_id`, `player_id` e sequência de decisão do jogador.

### Treinamento recorrente

- Rollout passa a armazenar flags de início de episódio, hidden state inicial por chunk e transições com identidade temporal.
- O sampler gera chunks contíguos por jogador; não embaralha decisões individuais entre sequências.
- O PPO usa truncated BPTT, com limites de sequência explícitos e máscara de reset.
- A validação deve garantir alinhamento entre observação, hidden state, ação, reward, next state e terminated/truncated.
- O estado recorrente é carregado entre rollouts durante treino contínuo.

### Checkpoint e retomada

- Versionar o contrato de memória: arquitetura, dimensões, dtype, reset policy, identidade, truncamento e hash.
- Checkpoints novos salvam pesos e metadados necessários à arquitetura recorrente.
- Como o Engine atual reinicia o lobby ao retomar um checkpoint e não serializa o estado do jogo, a retomada deve iniciar episódio novo e zerar hidden state/intenção. Nunca restaurar memória antiga sobre um estado novo.
- A continuidade entre rollouts sem interrupção permanece preservada.

### Recompensas e fronteira do Evaluator

- Manter reward v1 como baseline durante a introdução da memória.
- Qualquer reward temporal novo precisa ser causal, versionado, decomponível e auditável, com atribuição correta a jogador/episódio/decisão.
- Nenhum output decisório do Evaluator ou recomendação do Strategic Planner entra em observation, hidden state, intent target, reward, loss ou advantage.
- O Planner nativo pode permanecer como sistema shadow de auditoria e fonte de evidência factual; não pode fornecer a intenção-alvo do PPO.

## Alternativas consideradas

### 1. Continuar com policy feed-forward e aumentar features históricas

**Rejeitada como solução principal.** Pode ajudar a expor contadores e deltas, mas não permite ao PPO construir e atualizar uma memória interna geral. Pode ser usada como baseline ou para fatos temporais explícitos.

### 2. LSTM

**Não escolhida inicialmente.** É viável, mas a GRU oferece uma primeira implementação menor e mais simples de depurar. Reavaliar se os experimentos mostrarem limitação de capacidade.

### 3. Transformer temporal

**Adiada.** Aumenta custo, complexidade de masking, memória e risco de problemas de identidade/segmentação. Não há evidência de que a escala atual exija atenção temporal.

### 4. Imitação ou distillation do Evaluator

**Proibida.** Criaria dependência decisória e violaria a autonomia do PPO definida na issue.

### 5. Planner determinístico como controlador da ação

**Rejeitada.** O Planner pode continuar no shadow/auditoria, mas a policy PPO deve permanecer responsável pela ação concreta.

## Consequências

### Positivas

- O PPO pode aprender dependências temporais e manter intenção própria.
- A policy continua escolhendo ações sob action masks nativas.
- A arquitetura mantém separação entre fato observado, memória latente, ação e consequência.
- O sampler sequencial cria base para rewards delayed e atribuição temporal futura.

### Custos e riscos

- Rollout e minibatching precisam mudar de forma coordenada.
- BPTT aumenta uso de memória e exige escolha de comprimento de sequência/burn-in.
- Reset de jogadores eliminados, auto-reset de lobby e retomada de checkpoint precisam de testes rigorosos.
- A intenção latente não é interpretável por padrão; Viewer não deve inventar rótulos.
- A divergência atual de correlação Planner/semantic carrier precisa ser resolvida antes de concluir que as features estratégicas estão chegando corretamente.

## Critérios de validação da decisão

- Teste que prova isolamento de hidden state entre jogadores e episódios.
- Teste de reset em terminated, truncated, auto-reset e checkpoint resume.
- Teste que prova que o sampler mantém chunks contíguos e identidade estável.
- Teste de alinhamento hidden state/observation/action/reward/next state.
- Testes de invariância: alterar qualquer output decisório do Evaluator não pode alterar input, hidden state update, intent, reward ou ação PPO para o mesmo estado factual.
- Comparação controlada feed-forward vs GRU vs GRU+intent, com seeds e checkpoint inicial idênticos.
- Nenhuma ativação de reward shaping sem experimento separado e contrato causal.
