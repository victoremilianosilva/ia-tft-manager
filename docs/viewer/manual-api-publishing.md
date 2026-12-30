# Publicação manual de sessões Viewer

A publicação é iniciada exclusivamente pelo botão **Publicar partida…** no Viewer.
A captura e as tabelas originais do SQLite não são alteradas. A integração exige
uma sessão encerrada e usa o banco `viewer_session.sqlite3` selecionado pelo usuário.

## Configuração

- `TFT_LOGS_API_URL`: URL base da API. Se ausente, o Viewer sugere
  `https://staring-wince-saga.ngrok-free.dev`; a URL pode ser alterada no diálogo.
- `TFT_LOGS_INGEST_TOKEN`: token opcional para preencher o diálogo de
  `X-Ingest-Token`. O token não é gravado no SQLite nem no repositório.

O botão solicita confirmação antes de exportar ou enviar qualquer dado. A
transferência e a exportação executam em uma thread de trabalho, sem bloquear a UI.

## Outbox e retries

O primeiro clique valida integridade, schema, identidade e encerramento por meio
do `ViewerSQLiteAuditReader`. Em seguida, cria somente as tabelas aditivas
`api_publish_outbox` e `api_publish_finalization`. Nenhuma tabela de captura
é modificada.

Cada envelope recebe um UUID e os bytes NDJSON exatos são persistidos antes do
envio. Os metadados da sessão são publicados em eventos separados por chave. Valores
que ultrapassam 256 KiB são divididos em fragmentos Base64 de JSON UTF-8, cada
um com índice, total, tamanho e SHA-256 do valor original. A reconstrução concatena
os bytes decodificados em ordem, valida tamanho/hash e então interpreta o JSON;
nenhum conteúdo é truncado ou reserializado. Cada fragmento tem sua própria
identidade durável na outbox. Em reexecuções, o publicador reutiliza o mesmo
`event_id` e os mesmos bytes. Uma mudança posterior no registro de origem é sinalizada como erro em vez
de reescrever um evento já enfileirado.

Os lotes respeitam 256 eventos e 4 MiB por requisição. Cada item só é marcado
como confirmado após resposta individual `persisted` ou `duplicate`. Respostas
ausentes, `rejected` e `conflict` interrompem a publicação; o próximo clique
reenvia apenas itens ainda não confirmados. O manifesto de finalização só é
enviado quando todos os eventos da outbox estão confirmados.

## Exportação integral de logits

Antes do envio, são gerados em `ppo_logits_export_full/`:

- `ppo_decision_logits_all.jsonl`: todos os contextos canônicos de decisão,
  preservando o payload bruto integral e anexando a projeção de auditoria quando
  a identidade permite correlação.
- `ppo_decision_logits_all.csv`: campos brutos de policy e projeções compactas.
- `ppo_decision_logits_all.md`: cobertura de identidade e reconciliação.

Não há filtro econômico. Contextos sem identidade utilizável continuam no JSONL
com `identity_status=missing_or_invalid` e sem projeção inventada. A API recebe
eventos derivados das tabelas SQLite; os arquivos exportados permanecem locais.

## Limitações explícitas

O contrato do servidor não recebe automaticamente arquivos `.tft`, nem o
exportador envia o JSONL/CSV/MD como anexos. Os dados capturados são preservados
nos payloads dos eventos correspondentes. Se uma sessão antiga não tiver logits,
máscaras, estratégia ou identidade, o publicador não os reconstrói.
