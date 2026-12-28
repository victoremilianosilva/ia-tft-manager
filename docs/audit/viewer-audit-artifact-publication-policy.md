# Viewer audit artifact publication policy

## Versionable artifacts

The repository may contain the compact Markdown reports produced for a Viewer session, including the canonical audit reports under `viewer/sessions/<session>/audit/`, the Markdown generation trace, and Markdown summaries/manifests. The audit bundle manifest is the integrity index for the Markdown report set: it records each relative path, canonical byte count, and SHA-256 digest.

## Local-only artifacts

The following remain in the user's local session directory and must not be committed:

- Player session logs (`player_*_log.tft`).
- Machine-readable raw PPO decision exports (`audit_exports/*.jsonl`).
- SQLite databases, WAL/SHM files, transient JSON telemetry, and temporary build files.

The `.gitignore` rules enforce the raw-file exclusions while leaving Markdown reports eligible for explicit review and publication. The local audit pipeline continues to generate and validate the complete evidence; ignoring a file does not delete it from the user's session directory.

## Reproducibility

The local PPO export manifest records the export file count, total bytes, relative paths, sizes, and SHA-256 digests. The JSONL remains available locally for decision-by-decision analysis, while the compact Markdown summary and manifest can be reviewed without placing the raw vector export in Git.
