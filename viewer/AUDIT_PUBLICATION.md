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


## Exportar uma auditoria antiga sem reexecutá-la

Na janela de auditoria, **Gerar MDs compactos** converte um relatório legado já existente sem reexecutar as etapas de análise e remove os artefatos JSON/HTML antigos pertencentes à pasta `audit/`. Nas novas execuções, os Markdown são produzidos diretamente como entregáveis; o relatório estruturado usado pelas abas fica apenas em memória e não é armazenado na sessão.
