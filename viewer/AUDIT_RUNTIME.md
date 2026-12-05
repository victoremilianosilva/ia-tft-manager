# Viewer audit runtime: memory, streaming and checkpoints

## Memory budget

The Viewer audit accepts `--max-memory-mb N`. The limit is enforced against the process high-water resident set size (RSS), not a per-stage allocation delta. On Linux, `ru_maxrss` is reported in KiB and normalized to bytes; on macOS it is already bytes. On Windows, the implementation uses psutil's `peak_wset`. If the platform cannot provide a reliable high-water value while a limit is configured, the stage fails closed as `incomplete`.

The limit is checked at stage completion. It does not act as an operating-system hard cap and cannot prevent a transient allocation from occurring before the stage boundary. Use a process/container memory limit as an additional hard guard in production.

## Resource telemetry

The report's `resource_metrics` object contains:
- `input_file_count` and `input_bytes`: the sum of current source file sizes known at stage start. For partitioned artifacts this includes the pointer/manifest and all referenced parts supplied to the stage.
- `records_processed`: records explicitly counted by that stage; null means the stage does not yet expose a reliable count.
- `duration_seconds`: elapsed wall-clock time measured with a monotonic clock.
- `process_peak_rss_before_bytes`, `process_peak_rss_after_bytes`, and `process_peak_rss_bytes`: process-wide high-water RSS observations. These are not stage-local memory deltas.
- `status`: `completed`, `failed`, or `incomplete`. A report must not be represented as complete when a stage is incomplete.

## Streaming readers

Partitioned JSONL and legacy/partitioned `.tft` logs expose line/record iterators. The older document/string readers remain available for callers that explicitly require a complete in-memory value; they are not the bounded-memory path.

## Checkpoints

JSON checkpoints are atomically written and fingerprint every supplied input by resolved path, byte size and SHA-256. For partitioned artifacts, include the pointer (when present), manifest, referenced parts and discovered orphan parts. Any source change invalidates the cached stage. The player-log checkpoint stores the completed player-audit report and is keyed by the loop/composition analysis windows; the integrated-correlation checkpoint includes player logs, composition diagnostics and decision-context artifacts and uses the same configuration key. A corrupt or mismatched checkpoint is treated as a cache miss and the stage is recomputed. A checkpoint is saved only after the measured stage completes successfully. Checkpoints are local working artifacts; they are not a substitute for publishing the original session evidence.


## Diagnóstico da geração da auditoria no Viewer

Cada execução de `generate_complete_audit` mantém um rastreamento independente do pacote final em
`<sessão>/audit_generation_diagnostics/`. O arquivo `latest.json` aponta para a execução mais
recente, em `runs/<run_id>/generation_trace.json`.

O rastreamento registra:
- fase atual e histórico ordenado de eventos, com timestamp e duração;
- comando do subprocesso, diretório de trabalho e diretório temporário de saída;
- código de saída, presença/validade do relatório, status e telemetria;
- arquivos parciais preservados: relatório estruturado, status de execução e métricas de recursos;
- `stdout.log`, `stderr.log` e traceback do próprio pipeline (limitados aos últimos 128 KiB);
- último estágio de auditoria, status, contagem de progresso e erro, quando disponíveis;
- progresso ao vivo no Viewer, lendo o arquivo de telemetria enquanto o subprocesso está em execução;
- relatórios parciais já produzidos quando a validação de entregáveis ou a montagem do pacote falhar.

Fases registradas: `prepare_staging`, `audit_subprocess`, `validate_subprocess`,
`validate_deliverables`, `build_bundle_manifest` e `atomic_publish_local`.
A geração falha de forma fechada: evidências de diagnóstico não transformam uma auditoria
incompleta em auditoria válida e não substituem os critérios de conclusão integral.

Em caso de falha, consultar primeiro `audit_generation_diagnostics/latest.json`, abrir o
`generation_trace.json indicado e seguir os caminhos em `evidence`. O pacote anterior em
`<sessão>/audit/` permanece intacto quando uma nova geração não é concluída.


### Validação de integridade sem releitura integral

A auditoria interativa valida a estrutura do manifesto, a existência dos arquivos e partes,
os tamanhos declarados, as contagens e a ausência de partes órfãs. Ela não recalcula SHA-256
de cada payload particionado durante a geração, evitando uma segunda leitura integral dos
arquivos grandes. Os hashes continuam registrados nos manifestos e podem ser conferidos
explicitamente pelos validadores de publicação/integridade quando essa verificação for
necessária. Os leitores particionados usados pelo Viewer também deixam SHA desativado por
padrão; testes e rotinas de integridade podem solicitar `verify=True` explicitamente.
A validação estrutural não deve ser interpretada como verificação criptográfica.
