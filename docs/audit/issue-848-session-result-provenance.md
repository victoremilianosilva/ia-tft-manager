# Issue #848 — reconciliação de resultado final e proveniência da sessão

## Fronteiras canônicas de captura

O relatório separa duas fotografias:
- Progressão econômica (final_gold, final_level, final_hp): último state_after em que o jogador ainda estava vivo. Valores zerados após eliminação não são tratados como escolhas econômicas do PPO.
- Resultado terminal (terminal_*): último state_after observado no player log, mesmo quando contém eliminação. O registro conserva event_type, sequência, step, stage e round disponíveis.

HP zero sem alive/eliminated explícitos continua com status desconhecido. Contradição entre alive=true e eliminated=true é inconsistente.

## Identidade e comparação

Cada resultado preserva somente identidade fornecida no último evento: player_id, engine_instance_id, engine_match_id, episode_id, decision_sequence e player_decision_sequence. Nenhum ID é inferido do nome do arquivo, posição do array, timestamp ou outro jogador.

alive_player_ids é comparado somente quando a sessão publicou a lista e o player log contém player_id explícito. Colocações são verificadas no intervalo 1–8, com duplicatas reportadas. Cobertura completa exige oito player logs e oito posições distintas. Ausência permanece indisponível, nunca zero.

## Contadores e pareamento

Sequências por jogador, sequência global do Engine e sequência de eventos da sessão continuam em escopos separados. Não são somadas nem pareadas por proximidade temporal. Eventos forçados/fallback permanecem separados das ações PPO.

## Proveniência de treinamento

O relatório expõe a identidade source do run manifest: revision, tree_oid, working_tree_dirty e tracked_diff_sha256. Campos são validados por tipo/formato. Se source estiver ausente ou incompleta, o relatório indica not_recorded/partial; não reconstrói o checkout de treinamento usando o repositório atual. O diff hash descreve o diff rastreado e não afirma cobrir arquivos untracked.

## Desempenho e isolamento

A reconciliação consome estados já carregados dos player logs, fora do loop de decisão. Não adiciona telemetria ao hot path, não carrega checkpoints, não altera reward/observação/PPO e não usa Evaluator ou Controller como fonte. Nenhum artefato JSON/SQLite de sessão é adicionado ao Git.
