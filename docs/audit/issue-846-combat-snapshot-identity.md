# Issue #846 — identidade de snapshots de combate e intenções por unidade

## Escopo

Esta mudança é exclusivamente de auditoria/Viewer. O módulo `viewer/combat_snapshot_audit.py`
reconcilia snapshots embutidos nos contextos de decisão com a identidade nativa já preservada
pelo pipeline. Não participa da inferência PPO, do cálculo de reward, da seleção de ações ou do
treinamento.

## Identidade de combate

A associação exige os campos explícitos:

- identidade da partida/engine;
- jogador;
- rodada;
- sequência da decisão do Engine.

Quando o envelope de decisão também fornece lobby, instância do Engine, episódio ou sequência
do contexto estratégico, esses campos são validados também. Não há fallback por timestamp,
proximidade temporal, jogador aproximado ou rodada vizinha.

Os estados são independentes:

- `matched`: identidade completa e exata;
- `missing`: snapshot ou campos de identidade não registrados;
- `stale`: snapshot explicitamente marcado stale;
- `identity_incompatible`: um ou mais campos diferem do envelope esperado;
- `invalid`: payload ou validação do snapshot inválidos.

Origem, versão de schema/contrato, sequência de snapshot e timestamp lógico são expostos como
metadados. Metadados ausentes continuam indisponíveis; não são reconstruídos a partir de horário.

## Intenções por unidade

A auditoria da Composition Intelligence agora:

- inclui match, jogador, round, sequência global/per-player, composição e versão na chave de
  reconciliação;
- mantém SEEK, KEEP, HOLD, REPLACE, UPGRADE e SELL_CANDIDATE como valores observados;
- registra cópias agregadas e por estrela, estrelas atuais/alvo, cópias na loja e progresso
  para a próxima estrela quando emitidos pelo produtor;
- registra posição/slot somente quando o produtor a fornece;
- classifica posição ausente como `unavailable` para unidades em campo e `not_applicable`
  para unidades fora do tabuleiro;
- mantém stale, identidade incompleta e ausência de evidência em categorias separadas.

O contrato C++ agora aceita slots físicos observados em `UnitPriorityOwnedUnit.board_slots` e os
propaga até `unit_intentions.board_positions` como slot/linha/coluna na grade row-major 4×7.
A captura desses slots é opt-in por `UnitPriorityContext.include_audit_positions` (desligado
por padrão), evitando alocação/cópia adicional no caminho normal. Se o chamador não fornecer
os slots durante a captura de auditoria, a posição permanece explicitamente `unavailable`;
ela nunca é inferida a partir de `champion_id`.

## Isolamento PPO / Evaluator

Snapshots de combate, ameaças táticas e intenções do Planner permanecem dados de diagnóstico.
A comparação do Evaluator continua somente comparativa; nenhum desses campos é convertido em
label, teacher, reward ou entrada adicional da policy. Nenhuma dimensão de observação ou
contrato de checkpoint é alterada.

## Desempenho

A reconciliação é executada na geração do relatório, sobre os registros já persistidos. Não
adiciona instrumentação ao loop de decisão, ao hot path do Engine ou à inferência PPO. A saída
guarda no máximo 100 exemplos de identidade para inspeção, além de contadores agregados.
