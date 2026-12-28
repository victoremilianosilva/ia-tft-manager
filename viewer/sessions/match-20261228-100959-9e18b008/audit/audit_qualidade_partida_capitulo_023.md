<!-- source: audit_proveniencia_treinamento.md; part: 1/1 -->
# Proveniência do treinamento e checkpoint

- Estado: `checkpoint_present_manifest_not_found`.
- Checkpoint da sessão: C:\Users\cilio\Desktop\Ideia louca\ia-tft-manager\native_ppo_checkpoint.pt.
- SHA-256 declarado pela sessão: 577976d22ec12633b564279b9cf74e3b9198663adef65f85d41509ad8979a005.
- Artifact manifest: não encontrado.
- Run manifest: não encontrado.
- Hash binário do checkpoint recalculado: não.

## Erros

- Nenhum erro detectado na cadeia disponível.

## Identidade Git da origem do treinamento

- Estado: not_recorded.
- Commit/revision: indisponível.
- Tree OID: indisponível.
- Working tree dirty: indisponível.
- SHA-256 do diff rastreado: indisponível.

Dirty flag e diff hash descrevem o checkout no momento do treinamento, conforme o run manifest; não são inferidos do checkout usado para gerar esta auditoria.

## Limitações e avisos

- Checkpoint existe, mas nenhum artifact_manifest.json foi encontrado em seus diretórios ancestrais.

A ausência de referência explícita não é convertida em sucesso: o estado permanece not_linked ou checkpoint_present_manifest_not_found. O checkpoint não é carregado nem desserializado por esta auditoria.
