# Auditoria Viewer — exportação local

A auditoria do Viewer é executada e armazenada localmente. O aplicativo não oferece botão de publicação, não inicia upload ao fechar a janela e não envia logs, relatórios ou snapshots para o GitHub.

## Pacote para análise externa

Depois de executar a auditoria, use:

- os arquivos Markdown em `viewer/sessions/<match_id>/audit/`;
- os logs individuais `player_1_log.json` / `player_1_log.tft` até o jogador 8;
- manifestos pequenos de cobertura/identidade, quando necessários para explicar limitações.

Para uma análise compacta, comece por:

- `audit_contexto_compacto_index.md`;
- `audit_contexto_player_<n>.md`;
- `audit_contexto_ia.md`;
- `audit_action_evaluator_por_decisao.md`;
- `audit_economia.md`;
- `audit_sessao_integrado.md`;
- `audit_trilha_decisao_ppo.md`.

Os novos arquivos por jogador têm limite de 64 KiB cada e priorizam contexto pré-ação, identidade temporal, economia/custo de oportunidade, comparação PPO × Evaluator, mudanças de unidades e evidências explícitas de dano por UUID.

## Privacidade e limites

- O destino dos artefatos é a pasta local da sessão.
- Nenhuma credencial ou token do GitHub é necessário para executar/exportar a auditoria.
- Dados ausentes são marcados como indisponíveis, nunca tratados como zero.
- Dano por unidade só é apresentado quando existe evento de combate explícito correlacionado por UUID. Attack damage do catálogo não é dano efetivamente causado.
- O pacote Markdown é uma síntese auditável; os logs originais continuam sendo a evidência de origem.


O relatório estruturado é mantido somente em memória durante a execução para alimentar as abas da janela de auditoria. Nenhum relatório JSON, manifesto JSON ou diagnóstico JSON da auditoria permanece na sessão. A pasta `audit/` e os diagnósticos de execução são Markdown/logs. Os JSONs dos jogadores, metadados e demais registros estruturados gerados pelo Viewer permanecem intactos e continuam sendo entradas da auditoria.


## Exportação consolidada automática

Ao clicar em **Executar auditoria**, o Viewer também tenta exportar automaticamente a evidência PPO persistida em `viewer_session.sqlite3`. O resultado fica em `viewer/sessions/<match_id>/audit_exports/`:

- `ppo_decision_logits.jsonl`: vetores persistidos de logits, probabilidades e máscaras, contexto de decisão, estratégia e reconciliação com ações executadas;
- `ppo_decision_logits.md`: cobertura, contagens e limitações da exportação;
- `ppo_export_manifest.md`: tamanho e SHA-256 dos arquivos exportados.

O exportador é offline e somente leitura. Ele não reexecuta a política, não calcula logits ausentes, não altera o Evaluator, o PPO, recompensas ou o checkpoint. Quando uma sessão histórica não possui SQLite compatível, é criado `ppo_export_status.md` com a indisponibilidade explícita; dados ausentes nunca são inventados.

O CSV intermediário é removido: o JSONL preserva os vetores completos e é o único artefato de dados estruturados autorizado para versionamento. SQLite, WAL/SHM e arquivos temporários continuam fora do Git.

A auditoria Markdown e a exportação PPO são preparadas em staging e publicadas com rollback dos pacotes anteriores se a substituição falhar. O Viewer mostra os dois caminhos ao concluir. Nenhum upload ou commit é realizado automaticamente.

Para entregar o resultado, revise e adicione manualmente:
- os Markdown de `audit/`;
- os Markdown e, quando disponível, `audit_exports/ppo_decision_logits.jsonl`;
- os logs `.tft` originais que desejar incluir.

Não adicione `viewer_session.sqlite3`, arquivos WAL/SHM, checkpoints internos ou diretórios temporários.

## Exportar uma auditoria antiga sem reexecutá-la

Na janela de auditoria, **Gerar MDs + exportar PPO** converte um relatório legado já existente e também exporta as evidências PPO do SQLite sem reexecutar as etapas longas de análise. Isso permite completar a exportação de uma sessão auditada por uma versão anterior do Viewer. O botão remove apenas artefatos JSON/HTML antigos pertencentes à pasta `audit/`; os logs originais da sessão permanecem intactos.
