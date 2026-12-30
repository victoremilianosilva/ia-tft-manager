# Política de publicação dos artefatos de auditoria do Viewer

A sessão local continua sendo a fonte completa de evidências. A publicação Git contém os relatórios Markdown necessários à revisão e os arquivos brutos explicitamente aprovados (`player_*_log.tft` e `audit_exports/ppo_decision_logits.jsonl`). A geração e a validação locais não removem os demais arquivos brutos da sessão.

## Arquivos canônicos e versionáveis

- `viewer/sessions/<session>/audit/**/*.md`: relatórios canônicos enumerados e validados por `audit_bundle_manifest.md`, com tamanho canônico e SHA-256 por arquivo.
- `viewer/sessions/<session>/audit_exports/*.md`: relatório PPO, estado da exportação e manifesto de proveniência.
- `viewer/sessions/<session>/audit_exports/ppo_decision_logits.jsonl`: evidência bruta PPO aprovada para versionamento, contendo logits, máscaras, contexto de decisão, estratégia e reconciliação de execução.
- `viewer/sessions/<session>/player_*_log.tft`: logs brutos dos oito jogadores aprovados para versionamento.

O manifesto de cada bundle é a lista explícita dos arquivos Markdown que compõem aquela publicação. Arquivos ausentes do manifesto não fazem parte do bundle canônico.

## Evidências locais, não versionáveis

- `player_*_log.json` e outros JSON/JSONL de sessão, exceto o JSONL PPO explicitamente aprovado.
- Outros arquivos em `audit_exports/*.jsonl` que não sejam `ppo_decision_logits.jsonl`.
- SQLite, WAL/SHM, caches e demais arquivos de execução.

O pipeline preserva os arquivos brutos locais e não os apaga ao publicar a auditoria. O manifesto PPO registra separadamente Markdown versionável, o JSONL PPO versionável e eventuais JSONL locais, com contagem de registros, bytes e SHA-256.

## Validação

- `validate_viewer_audit_bundle.py --audit-dir <session>/audit` valida hashes, links e a regra de que o bundle contém somente Markdown.
- Os testes de política verificam que os logs `.tft` e o JSONL PPO aprovado permanecem versionáveis, enquanto SQLite, JSON e outros JSONL continuam ignorados.
