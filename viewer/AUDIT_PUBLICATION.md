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


O relatório estruturado completo fica em `.audit_internal/audit_report.json`, fora da pasta compartilhável, para alimentar as abas do Viewer. Não envie essa pasta nem os arquivos JSON internos; compartilhe somente os Markdown e os logs individuais dos players.


## Exportar uma auditoria antiga sem reexecutá-la

Na janela de auditoria, use **Gerar MDs compactos**. O Viewer lê o relatório estruturado já existente, gera o índice e os Markdown por jogador sem executar novamente as etapas de análise e move JSON/HTML antigos para `.audit_internal/legacy_artifacts/`. Assim, a pasta `audit/` fica pronta para compartilhar sem carregar o JSON gigante.
