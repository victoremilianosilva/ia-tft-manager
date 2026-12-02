# Auditoria independente do código atual — Native Decision Batch

**HEAD auditado:** `955f70f39607b7c98f83590dc1362e5d40c3fc60`  
**Branch:** `native-decision-batch/590-trainer-ppo`  
**PR:** #597  
**Escopo:** implementação atual, da Engine nativa ao Trainer/PPO, mais os scripts de validação/benchmark presentes no HEAD.  
**Método:** leitura direta dos arquivos e testes do HEAD; a auditoria anterior foi usada somente como referência de formato. Não foi usada como lista de achados nem como prova de correção.

## Resultado executivo

O caminho normal de treinamento está substancialmente nativo: a Engine gera a projeção semântica e as máscaras; o binding publica carriers agregados e owner-backed; a Policy trabalha sobre tensores; Rollout mantém buffers próprios e proveniência nativa; PPO executa GAE/otimização; o Trainer só faz bookkeeping e métricas de fronteira. Não encontrei reconstrução Python do estado factual completo da lobby no caminho normal.

A auditoria encontrou **dois problemas no novo código de comparação final**, um deles bloqueante. Eles precisam ser corrigidos antes de liberar #610. Não encontrei, nesta leitura estática, evidência suficiente para declarar uma regressão funcional na Engine/Policy/Rollout/PPO.

## Achados

### A-01 — BLOQUEANTE: comparador final contém sintaxe Python inválida

**Arquivo:** `scripts/compare_native_ppo_profiles.py:58`

A declaração de `REQUIRED_FUNCTIONAL_FIELDS` contém sequências literais `\\n` dentro da expressão, em vez de quebras de linha reais. O arquivo não é sintaticamente válido como Python.

Impacto:
- O workflow `.github/workflows/cpp-parity.yml` executa `python -m compileall` incluindo esse script.
- `tests/test_compare_native_ppo_profiles.py` importa o módulo diretamente.
- A etapa de comparação #610 chama esse script depois de gerar os três perfis.

**Conclusão:** o comparador não pode ser considerado executável até corrigir a declaração e validar compileall + testes do comparador.

### A-02 — ALTO: o gate de paridade funcional não exige todos os campos semânticos/de identidade

**Arquivos:** `scripts/compare_native_ppo_profiles.py:42-58, 286-307`

`FUNCTIONAL_FIELDS` inclui:
- `semantic.trait_ids`
- `semantic.contract_hash`
- `native.decision_hashes`
- `native.next_hashes`

Mas `REQUIRED_FUNCTIONAL_FIELDS` exige somente o carrier numérico e os IDs de campeões, além das saídas PPO. Se um dos campos acima estiver ausente nos três relatórios, o comparador classifica-o como `not_available` e não falha. Portanto, a comparação pode passar sem comprovar toda a identidade/hash semântico v8 e o alinhamento nativo que o relatório diz comparar.

A bateria de testes atual cria relatórios sintéticos contendo todos esses campos; não há teste cobrindo a ausência de cada campo obrigatório.

**Conclusão:** tornar obrigatórios os campos necessários ao contrato de paridade (incluindo trait IDs, hash do contrato semântico e hashes de decisão/próximo estado) e adicionar testes de ausência individual.

## Revisão independente do caminho de produção

### 1. Engine e projeção semântica

- `TFTEngine::reset/step` sempre captura a projeção semântica nativa; a captura de `AuditSnapshot` completo é condicional a `capture_audit_snapshot`.
- `capture_semantic_projection()` declara e implementa caminho próprio: não constrói nem percorre `AuditSnapshot`, histórico temporal, eventos de combate, diagnósticos do pool ou histórico anti-loop.
- A projeção é associada à identidade/geração da decisão e contém carriers tipados para numeric, champion IDs, trait IDs e identidade das entidades.
- A validação estrutural do contexto completo e a disponibilidade parcial/desconhecida são tratadas separadamente; os testes cobrem snapshots completos, ausentes e parciais.

**Resultado:** não identifiquei construção obrigatória de snapshot completo no caminho PPO.

### 2. NativeDecisionBatch e bindings

- `NativeDecisionBatch` publica observações, máscaras, rewards, dones e fatos terminais em arrays contíguos agregados.
- Os resultados por Engine são copiados para os buffers agregados do batch no lado C++; portanto, o transporte é contíguo e owner-backed, mas não é zero-copy entre os vetores internos independentes de cada Engine e o batch agregado.
- A projeção semântica e os blocos de item mantêm ownership nativo e views; o contexto de eventos de Rollout é um carrier C++ indexado, validado sem chamar seu adaptador `__getitem__`.
- Materialização de dicionários/listas completos permanece nas APIs de inspeção e nos caminhos públicos/diagnósticos.
- O auto-reset mantém separados o resultado da transição e o estado seguinte. No caminho sem lobbies terminais, observações/máscaras são compartilhadas; com terminais, as linhas de reset são incorporadas ao batch seguinte.

**Resultado:** arquitetura consistente com a meta de não reconstruir fatos da Engine em Python. A cópia C++ para formar o batch agregado é um custo real e deve ser contabilizado no benchmark, não descrito como zero-copy ponta a ponta.

### 3. NativePPOInputBatch e Policy

- `NativePPOInputBatch` valida shape, dtype, contiguidade, layout packed das máscaras, contrato v8 e views de item sobre o carrier numérico.
- CPU `torch.as_tensor` pode manter compartilhamento com o NumPy; em CUDA há transferência dos carriers agregados para o device.
- Os blocos de item são reconstruídos como views Torch do tensor numérico agregado, evitando transferir cada bloco separadamente.
- A Policy consome tensores numéricos/IDs e máscaras nomeadas sob demanda; a construção das features de entidades é vetorizada, sem loop Python por jogador para reconstruir estado.
- Os loops de distribuição são condicionados ao tipo de ação/head e pertencem à inferência/replay PPO.

**Resultado:** não encontrei conversão Python de estado factual nem materialização de dicionários por jogador no caminho normal da Policy.

### 4. Rollout, GAE, PPO e Trainer

- Rollout recebe os tensores e copia os dados necessários para buffers persistentes; essa cópia é esperada para reter a experiência ao longo dos steps.
- A proveniência de eventos permanece no carrier nativo; Rollout valida o contrato e guarda os owners, sem expandir eventos em mappings.
- GAE percorre o eixo temporal em ordem reversa e calcula por agente; o loop temporal é inerente ao algoritmo.
- PPO usa minibatches por índices e faz cópias de gather para os minibatches; isso é esperado na otimização.
- O Trainer converte ações para NumPy na fronteira de execução da Engine; rewards/dones são achatados por views contíguas e enviados ao device.
- Métricas de anti-loop são lidas uma vez por update. O loop por lobby para ranking/placement só roda quando uma lobby termina; não é uma reconstrução por lobby a cada decisão.
- O teste integrado `tests/test_native_training_pipeline_integration.py` executa Trainer real, coleta transições da Engine nativa, calcula GAE, chama PPO.update e verifica gradientes e alteração efetiva dos parâmetros.

**Resultado:** os loops e cópias restantes observados pertencem a fronteiras necessárias (Engine batch, armazenamento de Rollout, minibatches, GAE, métricas terminais) ou ao próprio PPO. Não encontrei reconstrução Python do estado da lobby no hot path.

### 5. Paralelismo e CombatEngine

- `NativeLobbyBatchManager` usa pool persistente, limita workers e distribui reset/step/autoreset por índice de lobby.
- O parsing das ações e a montagem dos resultados permanecem na thread chamadora; os workers recebem somente dados C++ e Engines independentes.
- Falhas são capturadas por índice e reemitidas em ordem determinística; falhas parciais invalidam o batch.
- Sidecars estratégicos forçam fallback sequencial para evitar concorrência sobre arquivos.
- `CombatEngine` prepara índices de unidades com efeitos genéricos e queimaduras ativas; o event loop percorre esses índices, preservando ordem por índice e removendo queimaduras expiradas/mortas.

**Resultado:** implementação coerente com execução independente por lobby e redução de varreduras globais no loop de eventos. Os testes atuais cobrem paridade serial/paralela, ordenação, falha de worker e auto-reset simultâneo.

## Evidência de testes existente no HEAD

- `tests/test_native_training_pipeline_integration.py`: caminho Engine → Rollout → GAE → PPO update e alteração de pesos.
- `tests/test_native_ppo_input_batch.py`: ownership/compartilhamento dos carriers, views de item, contrato e teste CUDA condicional.
- `tests/test_lobby_batch_manager.py`: BUY, REROLL/XP, MOVE BENCH→BOARD, MOVE BOARD, SELL, PASS/eventos, EQUIP, ANVIL, CRAFT+EQUIP; paridade serial/paralela, falha e auto-reset.
- `cpp/tests/test_native_worker_pool.cpp`: concorrência real de workers persistentes.
- `cpp/tests/test_native_decision_context.cpp`: ownership, identidade e estados de disponibilidade.

## Estado de CI e validação

- HEAD auditado: `955f70f39607b7c98f83590dc1362e5d40c3fc60`.
- O workflow C++ iniciado para esse HEAD foi cancelado; os demais resultados recentes observados pertencem a SHAs anteriores. Portanto, **não há CI completo verde comprovado para o HEAD auditado**.
- A sintaxe inválida identificada em A-01 é suficiente para bloquear a etapa de compileall e o comparador; não considero o benchmark liberado.
- Nenhum benchmark foi executado nesta auditoria.

## Correções aplicadas aos achados

### A-01 — corrigido no código
- A declaração de `REQUIRED_FUNCTIONAL_FIELDS` foi reescrita com sintaxe Python válida.
- A importação do módulo e o `compileall` ainda dependem da conclusão dos workflows no novo HEAD.

### A-02 — corrigido no código e coberto por regressão
- `semantic.trait_ids`, `semantic.contract_hash`, `native.decision_hashes` e `native.next_hashes` agora fazem parte de `REQUIRED_FUNCTIONAL_FIELDS`.
- Foram adicionados quatro casos parametrizados que removem cada campo de todos os relatórios e exigem falha do comparador, cobrindo precisamente o cenário em que os três relatórios omitiam o mesmo campo.
- O teste também confirma que o relatório registra o campo como `not_available` em `functional_mismatches`.

**Commits de correção:** `4058ce02a171aad2c59f1af36034802e10836afc` (comparador), `0f4ea231f39ce17ed1928717a9ac0a744d0ac624` (testes de ausência) e `9260a8d504c3880c76c1645f0c80dc7f3172792e` (consistência entre campos obrigatórios e schema).  
**CI:** `TFT unified audit tests` passou no commit `0f4ea231`; `Strategic and economic native tests` ainda estava em execução na última consulta; `C++ native engine` e `Combat ownership sanitizers` foram cancelados. O commit adicional de teste `9260a8d` ainda não tem execução de workflow associada. Portanto, não declaro CI completo verde. #610 continua bloqueada até validar o HEAD final com os quatro workflows.

## Conclusão

A cadeia de produção Engine → batch nativo → Policy → Rollout → GAE → PPO → Trainer está estruturalmente alinhada à arquitetura pretendida, sem evidência encontrada de reconstrução Python de estado factual no hot path.

A auditoria atual **não está aprovada para liberar #610** até resolver A-01 e A-02, executar testes específicos para os casos de ausência no gate funcional e obter CI completo verde no novo HEAD.