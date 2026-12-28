# Política de publicação dos artefatos de auditoria do Viewer

A sessão local continua sendo a fonte completa de evidências. A publicação Git contém apenas os relatórios Markdown necessários à revisão; a geração e a validação locais não removem os arquivos brutos da sessão.

## Arquivos canônicos e versionáveis

- `viewer/sessions/<session>/audit/**/*.md`: relatórios canônicos enumerados e validados por `audit_bundle_manifest.md`, com tamanho canônico e SHA-256 por arquivo.
- `viewer/sessions/<session>/audit_exports/*.md`: relatório resumido PPO, estado da exportação e manifesto de proveniência.
- Diagnósticos Markdown podem ser versionados quando necessários para explicar a geração, desde que não contenham caminhos locais ou dados temporários.

O manifesto de cada bundle é a lista explícita dos arquivos Markdown que compõem aquela publicação. Arquivos ausentes do manifesto não fazem parte do bundle canônico.

## Evidências locais, não versionáveis

- `player_*_log.tft`: logs brutos da partida.
- `audit_exports/*.jsonl`: vetores PPO brutos, logits, probabilidades e máscaras.
- SQLite, JSON/JSONL temporários, caches e demais arquivos de execução.

Esses arquivos permanecem no diretório local da sessão para auditoria e reprocessamento. O pipeline não os apaga como parte da publicação Markdown. Os manifests registram referências, bytes, SHA-256 e, para o JSONL PPO, contagem de registros; o relatório PPO registra schema SQLite e cobertura. Assim, a integridade da evidência local pode ser conferida sem incluir o payload bruto no histórico Git.

## Validação

- `validate_viewer_audit_bundle.py --audit-dir <session>/audit` valida hashes, links e a regra de que o bundle contém somente Markdown.
- Os testes de política verificam que `.tft` e JSONL são ignorados pelo Git, que Markdown permanece versionável e que nenhum artefato bruto de sessão está rastreado.
