"""Generate a compact, local-only Markdown audit bundle for one Viewer session."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_AUDIT_OUTPUTS = (
    "audit_contexto_compacto_index.md",
    "audit_qualidade_partida.md",
)
DIAGNOSTICS_ROOT = "audit_generation_diagnostics"
_CAPTURE_LIMIT = 128 * 1024


def _read_json_if_valid(path: Path | None) -> dict | None:
    """Read transient JSON produced inside the temporary audit workspace."""
    if path is None or not path.is_file():
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    return value if isinstance(value, dict) else None


def _canonical_markdown_stats(path: Path) -> tuple[int, str]:
    """Hash UTF-8 Markdown with universal newline normalization, using bounded memory."""
    digest = hashlib.sha256()
    size_bytes = 0
    # newline=None converts CRLF and lone CR to LF while streaming text.
    with path.open("r", encoding="utf-8", newline=None) as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), ""):
            canonical = chunk.encode("utf-8")
            digest.update(canonical)
            size_bytes += len(canonical)
    return size_bytes, digest.hexdigest()


def _write_audit_bundle_manifest(audit_dir: Path) -> dict:
    files = []
    for path in sorted(audit_dir.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Link simbólico não permitido no pacote de auditoria: {path}")
        if not path.is_file() or path.name == "audit_bundle_manifest.md":
            continue
        relative = path.relative_to(audit_dir).as_posix()
        if path.suffix.casefold() != ".md":
            raise ValueError(f"Arquivo não Markdown encontrado no pacote de auditoria: {relative}")
        if path.name.endswith((".tmp", ".temp")):
            raise ValueError(f"Arquivo temporário encontrado no pacote de auditoria: {relative}")
        stat = path.stat()
        canonical_size, canonical_digest = _canonical_markdown_stats(path)
        files.append({
            "path": relative,
            "size_bytes": canonical_size,
            "sha256": canonical_digest,
            "modified_ns": stat.st_mtime_ns,
        })
    if not files:
        raise ValueError("A auditoria não produziu arquivos para exportação.")
    manifest = {
        "schema_version": 4,
        "format": "tft_viewer_local_audit_bundle",
        "integrity": "sha256_per_file_excluding_manifest",
        "file_count": len(files),
        "total_bytes": sum(item["size_bytes"] for item in files),
        "files": files,
    }
    lines = [
        "# Manifesto do pacote de auditoria",
        "",
        f"- Versão do formato: {manifest['schema_version']}",
        f"- Arquivos: {manifest['file_count']}",
        f"- Tamanho total: {manifest['total_bytes']} bytes",
        "- Integridade: SHA-256 por arquivo Markdown (manifesto excluído para evitar autorreferência)",
        "",
        "| Arquivo | Bytes | SHA-256 | Modificado (ns) |",
        "|---|---:|---|---:|",
    ]
    lines.extend(
        f"| {item['path']} | {item['size_bytes']} | {item['sha256']} | {item['modified_ns']} |"
        for item in files
    )
    target = audit_dir / "audit_bundle_manifest.md"
    temporary = target.with_name(target.name + ".tmp")
    temporary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    temporary.replace(target)
    return manifest


class _GenerationTrace:
    """Durable phase trace; failure evidence survives temporary build cleanup."""

    def __init__(self, session_root: Path) -> None:
        self.run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8]
        self.root = session_root / DIAGNOSTICS_ROOT / "runs" / self.run_id
        diagnostics_root = session_root / DIAGNOSTICS_ROOT
        diagnostics_root.mkdir(parents=True, exist_ok=True)
        # Remove JSON traces from older audit versions; these are audit-owned,
        # not Viewer player/session logs.
        for legacy_artifact in diagnostics_root.rglob("*"):
            if (
                legacy_artifact.is_file()
                and not legacy_artifact.is_symlink()
                and legacy_artifact.suffix.casefold() != ".md"
            ):
                legacy_artifact.unlink()
        self.latest = diagnostics_root / "latest.md"
        self.started_at = datetime.now(timezone.utc).isoformat()
        self.started_clock = time.perf_counter()
        self.events: list[dict] = []
        self.phase = "initializing"
        self.evidence: dict = {}
        self._last_progress_signature = None
        self._record("started", "Geração da auditoria iniciada.")

    def _record(self, status: str, message: str, **details) -> None:
        event = {
            "sequence": len(self.events) + 1,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "phase": self.phase,
            "status": status,
            "message": message,
        }
        if details:
            event["details"] = details
        self.events.append(event)
        self.persist({"status": "running", "last_event": event})

    def set_phase(self, phase: str, message: str, **details) -> None:
        self.phase = phase
        self._record("running", message, **details)

    def persist(self, state: dict) -> None:
        status = state.get("status", "running")
        duration = round(time.perf_counter() - self.started_clock, 3)
        lines = [
            "# Diagnóstico da geração da auditoria",
            "",
            f"- Execução: {self.run_id}",
            f"- Início: {self.started_at}",
            f"- Atualização: {datetime.now(timezone.utc).isoformat()}",
            f"- Estado: **{status}**",
            f"- Fase: `{self.phase}`",
            f"- Duração: {duration:.3f} s",
            "",
            "## Eventos",
            "",
            "| # | Horário | Fase | Estado | Evento |",
            "|---:|---|---|---|---|",
        ]
        for event in self.events:
            message = str(event.get("message", "")).replace("|", "\\|").replace("\n", " ")
            lines.append(
                f"| {event['sequence']} | {event['timestamp']} | `{event['phase']}` | "
                f"{event['status']} | {message} |"
            )
            details = event.get("details")
            if details:
                lines.append("")
                lines.append(f"  - Detalhes: {details}")
        if self.evidence:
            lines.extend(["", "## Evidências", ""])
            for name, value in self.evidence.items():
                lines.append(f"- **{name}:** {value}")
        for key in ("error_type", "error_message"):
            if state.get(key):
                lines.append(f"- **{key}:** {state[key]}")
        self.root.mkdir(parents=True, exist_ok=True)
        target = self.root / "generation_trace.md"
        temporary = target.with_name(target.name + ".tmp")
        temporary.write_text("\n".join(lines) + "\n", encoding="utf-8")
        temporary.replace(target)
        latest_text = (
            "# Última geração de auditoria\n\n"
            f"- Execução: `{self.run_id}`\n"
            f"- Estado: **{status}**\n"
            f"- Fase: `{self.phase}`\n"
            f"- Diagnóstico: [generation_trace.md](runs/{self.run_id}/generation_trace.md)\n"
        )
        latest_tmp = self.latest.with_name(self.latest.name + ".tmp")
        latest_tmp.write_text(latest_text, encoding="utf-8")
        latest_tmp.replace(self.latest)

    def update_audit_progress(self, telemetry: dict, notify: Callable[[str], None]) -> None:
        stages = telemetry.get("stages", []) if isinstance(telemetry, dict) else []
        running = [
            stage for stage in stages
            if isinstance(stage, dict) and stage.get("status") == "running"
        ]
        if running:
            stage = running[-1]
            name = str(stage.get("name") or "<etapa sem nome>")
            processed = int(stage.get("progress_records", 0) or 0)
            signature = (name, "running", processed)
            if signature == self._last_progress_signature:
                return
            self._last_progress_signature = signature
            self._record(
                "progress",
                f"Etapa de auditoria em execução: {name}.",
                current_stage=name,
                records_processed=processed,
                input_file_count=stage.get("input_file_count"),
                input_bytes=stage.get("input_bytes"),
                duration_seconds=stage.get("duration_seconds"),
            )
            notify(f"Auditoria em andamento: {name} · {processed} registros processados.")
            return
        completed = [
            stage for stage in stages
            if isinstance(stage, dict) and stage.get("status") == "completed"
        ]
        if completed:
            last = completed[-1]
            signature = (str(last.get("name")), "completed", len(completed))
            if signature != self._last_progress_signature:
                self._last_progress_signature = signature
                self._record(
                    "progress",
                    f"Etapa concluída: {last.get('name', '<etapa sem nome>')}.",
                    completed_stage_count=len(completed),
                    last_stage=last.get("name"),
                    duration_seconds=last.get("duration_seconds"),
                )
                notify(
                    f"Auditoria: {len(completed)} etapas concluídas; "
                    f"última: {last.get('name', '<etapa sem nome>')}."
                )

    def attach_process_evidence(
        self,
        *,
        stdout: str,
        stderr: str,
        status_source: Path | None,
        telemetry_source: Path | None,
        process_metadata: dict | None = None,
    ) -> dict:
        evidence = self.root / "evidence"
        evidence.mkdir(parents=True, exist_ok=True)
        copied = {}
        for label, source in (
            ("execution_status", status_source),
            ("resource_metrics", telemetry_source),
        ):
            document = _read_json_if_valid(source)
            if document is None:
                continue
            target = evidence / f"{label}.md"
            lines = [f"# Evidência: {label.replace('_', ' ')}", ""]
            if label == "execution_status":
                lines.extend(f"- {key}: {value}" for key, value in document.items())
                if document.get("error"):
                    lines.extend(["", "## Erro", "", str(document["error"])])
            else:
                stages = document.get("stages", [])
                lines.extend([
                    f"- Completa: {document.get('complete', False)}",
                    f"- Etapas registradas: {len(stages) if isinstance(stages, list) else 0}",
                    "",
                    "| Etapa | Estado | Registros | Duração (s) | Erro |",
                    "|---|---|---:|---:|---|",
                ])
                if isinstance(stages, list):
                    for stage in stages:
                        if isinstance(stage, dict):
                            escaped_error = str(stage.get("error", "—")).replace("|", "\\|")
                            lines.append(
                                f"| {stage.get('name', '—')} | {stage.get('status', '—')} | "
                                f"{stage.get('progress_records', '—')} | {stage.get('duration_seconds', '—')} | "
                                f"{escaped_error} |"
                            )
            target.write_text("\n".join(lines) + "\n", encoding="utf-8")
            copied[label] = {
                "path": target.relative_to(self.root).as_posix(),
                "size_bytes": target.stat().st_size,
            }
        for label, value in (("stdout", stdout), ("stderr", stderr)):
            if value:
                target = evidence / f"{label}.md"
                # communicate() already drained the complete pipe; preserve the
                # complete stream here instead of keeping only a trailing slice.
                target.write_text(
                    f"# {label.upper()}\n\n```text\n{value}\n```\n",
                    encoding="utf-8", errors="replace",
                )
                copied[label] = {
                    "path": target.relative_to(self.root).as_posix(),
                    "size_bytes": target.stat().st_size,
                    "truncated": False,
                }
        if process_metadata:
            target = evidence / "process.md"
            lines = ["# Processo auditor", ""]
            for key in (
                "pid", "returncode", "duration_seconds", "stdout_chars",
                "stderr_chars", "working_directory",
            ):
                if key in process_metadata:
                    lines.append(f"- {key}: {process_metadata[key]}")
            command = process_metadata.get("command")
            if command:
                lines.extend(["", "## Comando", "", "```text", " ".join(map(str, command)), "```"])
            target.write_text("\n".join(lines) + "\n", encoding="utf-8")
            copied["process"] = {
                "path": target.relative_to(self.root).as_posix(),
                "size_bytes": target.stat().st_size,
            }
        self.evidence.update(copied)
        self.persist({"status": "running", "evidence_captured": True})
        return copied

    def attach_staging_evidence(self, staging_dir: Path) -> None:
        evidence_root = self.root / "evidence" / "staging"
        copied = []
        for source in sorted(staging_dir.rglob("*")):
            if (source.is_symlink() or not source.is_file()
                    or source.suffix.casefold() != ".md"
                    or source.name.endswith((".tmp", ".temp"))):
                continue
            relative = source.relative_to(staging_dir)
            target = evidence_root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            copied.append({
                "path": target.relative_to(self.root).as_posix(),
                "size_bytes": target.stat().st_size,
            })
        self.evidence["staging_outputs"] = copied
        self.persist({"status": "running", "staging_evidence_captured": True})

    def attach_pipeline_traceback(self, formatted_traceback: str) -> None:
        evidence = self.root / "evidence"
        evidence.mkdir(parents=True, exist_ok=True)
        target = evidence / "pipeline_traceback.md"
        target.write_text(
            "# Pipeline traceback\n\n```text\n"
            + formatted_traceback
            + "\n```\n",
            encoding="utf-8", errors="replace",
        )
        self.evidence["pipeline_traceback"] = {
            "path": target.relative_to(self.root).as_posix(),
            "size_bytes": target.stat().st_size,
            "truncated": False,
        }
        self.persist({"status": "running", "pipeline_traceback_captured": True})

    def fail(self, error: BaseException, **details) -> Path:
        self._record(
            "failed",
            f"{type(error).__name__}: {error}",
            error_type=type(error).__name__,
            error_message=str(error),
            **details,
        )
        self.persist({
            "status": "failed",
            "complete": False,
            "error_type": type(error).__name__,
            "error_message": str(error),
        })
        return self.root

    def complete(self, **details) -> None:
        self._record("completed", "Pacote de auditoria gerado e persistido.", **details)
        self.persist({"status": "completed", "complete": True})


def _execution_failure_reason(
    *,
    returncode: int,
    execution_status: dict | None,
    telemetry: dict | None,
) -> str:
    if returncode != 0:
        detail = (execution_status or {}).get("error")
        return (
            f"Processo auditor terminou com código {returncode}"
            + (f": {detail}" if detail else ". Consulte stderr e o diagnóstico da execução.")
        )
    if not isinstance(execution_status, dict):
        return "audit_execution_status.json ausente ou inválido."
    if execution_status.get("status") != "completed":
        return (
            "audit_execution_status.json: status deveria ser 'completed', "
            f"mas recebeu {execution_status.get('status')!r}."
        )
    if execution_status.get("complete") is not True:
        return "audit_execution_status.json: complete deveria ser true."
    stages = (telemetry or {}).get("stages", [])
    failed = [
        stage for stage in stages
        if isinstance(stage, dict) and stage.get("status") in ("failed", "incomplete")
    ]
    if failed:
        last = failed[-1]
        return (
            "Telemetria contém etapa não concluída: "
            f"{last.get('name', '<sem nome>')} ({last.get('status')}). "
            f"{last.get('error', '')}".strip()
        )
    has_running_stage = any(
        isinstance(stage, dict) and stage.get("status") == "running"
        for stage in stages
    )
    if (
        not isinstance(telemetry, dict)
        or telemetry.get("complete") is not True
        or has_running_stage
    ):
        # The execution envelope is written only after the audit's main stages
        # have completed. It carries an in-memory resource snapshot, allowing
        # the pipeline to survive a transient Windows lock on the sidecar JSON.
        fallback = execution_status.get("resource_metrics")
        fallback_stages = fallback.get("stages", []) if isinstance(fallback, dict) else []
        fallback_failed = [
            stage for stage in fallback_stages
            if isinstance(stage, dict)
            and stage.get("status") in ("failed", "incomplete", "running")
        ]
        if not isinstance(fallback, dict) or fallback.get("complete") is not True or fallback_failed:
            return "audit_resource_metrics.json ausente ou marcado como incompleto."
    return "Auditoria não confirmou conclusão integral."


def _run_audit_subprocess(
    command: list[str],
    *,
    cwd: Path,
    telemetry_path: Path,
    trace: _GenerationTrace,
    notify: Callable[[str], None],
):
    """Drain complete subprocess output while polling durable stage telemetry."""
    started_at = time.monotonic()
    process = subprocess.Popen(
        command,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    result: dict[str, str | BaseException] = {}

    def _communicate() -> None:
        try:
            stdout, stderr = process.communicate()
            result["stdout"] = stdout or ""
            result["stderr"] = stderr or ""
        except BaseException as exc:
            result["error"] = exc
            result["traceback"] = traceback.format_exc()

    reader = threading.Thread(target=_communicate, name="viewer-audit-output-reader")
    reader.start()
    while reader.is_alive():
        telemetry = _read_json_if_valid(telemetry_path)
        if telemetry is not None:
            trace.update_audit_progress(telemetry, notify)
        reader.join(timeout=0.5)
    reader.join()
    if "error" in result:
        detail = str(result["error"])
        error_traceback = str(result.get("traceback", ""))
        raise RuntimeError(
            "Falha ao coletar stdout/stderr do auditor: "
            + detail + ("\n" + error_traceback if error_traceback else "")
        ) from result["error"]
    final_telemetry = _read_json_if_valid(telemetry_path)
    if final_telemetry is not None:
        trace.update_audit_progress(final_telemetry, notify)
    stdout = str(result.get("stdout", ""))
    stderr = str(result.get("stderr", ""))
    metadata = {
        "pid": getattr(process, "pid", None),
        "returncode": process.returncode,
        "duration_seconds": round(time.monotonic() - started_at, 3),
        "stdout_chars": len(stdout),
        "stderr_chars": len(stderr),
        "working_directory": str(cwd),
        "command": list(command),
    }
    return type(
        "AuditProcessResult",
        (),
        {
            "returncode": process.returncode,
            "stdout": stdout,
            "stderr": stderr,
            "metadata": metadata,
        },
    )()


def export_existing_context_markdown(session_root: str | Path) -> dict:
    """Convert a legacy audit JSON report once, then remove audit-generated JSON artifacts."""
    root = Path(session_root).expanduser().resolve()
    audit_dir = root / "audit"
    candidates = (
        root / ".audit_internal" / "audit_report.json",
        audit_dir / "audit_report.json",
    )
    report_path = next((path for path in candidates if path.is_file()), None)

    if report_path is not None:
        from viewer.audit_report_io import load_audit_report
        from viewer.audit_context_export import build_context_markdown_documents

        report = load_audit_report(report_path, returncode=0)
        documents = build_context_markdown_documents(report)
    elif (audit_dir / "audit_contexto_compacto_index.md").is_file():
        documents = {}
    else:
        raise FileNotFoundError(
            "Não há relatório legado nem pacote Markdown existente. "
            "Execute a auditoria completa uma vez."
        )

    audit_dir.mkdir(parents=True, exist_ok=True)
    for name, content in documents.items():
        target = audit_dir / name
        temporary = target.with_name(target.name + ".tmp")
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(target)

    overview = audit_dir / "audit_report.md"
    if overview.is_file():
        current = overview.read_text(encoding="utf-8")
        link = "- [Pacote compacto de contexto para auditoria externa](audit_contexto_compacto_index.md)"
        if link not in current:
            overview.write_text(current.rstrip() + "\n\n" + link + "\n", encoding="utf-8")

    # Remove only audit-owned JSON artifacts. Viewer player logs and session
    # metadata live at the session root and are deliberately untouched.
    for artifact in list(audit_dir.rglob("*")):
        if artifact.is_file() and not artifact.is_symlink() and artifact.suffix.casefold() != ".md":
            artifact.unlink()
    if report_path is not None and report_path.exists():
        report_path.unlink()
    legacy_cache = root / ".audit_internal"
    if legacy_cache.is_dir():
        for artifact in legacy_cache.rglob("*.json"):
            if artifact.is_file() and not artifact.is_symlink():
                artifact.unlink()
        for directory in sorted(
            (path for path in legacy_cache.rglob("*") if path.is_dir()),
            key=lambda path: len(path.parts),
            reverse=True,
        ):
            try:
                directory.rmdir()
            except OSError:
                pass
        try:
            legacy_cache.rmdir()
        except OSError:
            pass

    bundle = _write_audit_bundle_manifest(audit_dir)
    # Existing sessions can receive the PPO export without repeating the full audit.
    with tempfile.TemporaryDirectory(prefix=".audit-exports-build-", dir=root) as build:
        staging_exports = Path(build) / "audit_exports"
        _preserve_local_ppo_exports(root / "audit_exports", staging_exports)
        ppo_export = _generate_ppo_export(root, staging_exports)
        exports_dir = root / "audit_exports"
        backup_exports = root / f".audit-exports-previous-{uuid.uuid4().hex}"
        if exports_dir.exists():
            exports_dir.rename(backup_exports)
        try:
            staging_exports.rename(exports_dir)
        except Exception:
            if backup_exports.exists():
                backup_exports.rename(exports_dir)
            raise
        if backup_exports.exists():
            shutil.rmtree(backup_exports)
    if ppo_export["status"] == "completed":
        ppo_export["jsonl"] = str(exports_dir / "ppo_decision_logits.jsonl")
        ppo_export["report"] = str(exports_dir / "ppo_decision_logits.md")
    return {
        "report_path": None,
        "file_count": bundle["file_count"],
        "total_bytes": bundle["total_bytes"],
        "files": bundle["files"],
        "export_dir": str(exports_dir),
        "ppo_export": ppo_export,
    }


def _preserve_local_ppo_exports(existing_dir: Path, staging_dir: Path) -> None:
    """Carry forward local raw JSONL evidence when rebuilding a Markdown export directory."""
    if not existing_dir.is_dir():
        return
    for source in existing_dir.rglob("*.jsonl"):
        if source.is_symlink() or not source.is_file():
            continue
        relative = source.relative_to(existing_dir)
        target = staging_dir / relative
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)


def _write_ppo_export_manifest(export_dir: Path) -> dict:
    """Hash Markdown reports and explicitly classify the approved raw PPO JSONL."""
    published_files = []
    versioned_artifacts = []
    local_artifacts = []
    for path in sorted(export_dir.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Link simbólico não permitido na exportação PPO: {path}")
        if not path.is_file() or path.name == "ppo_export_manifest.md":
            continue
        suffix = path.suffix.casefold()
        if suffix not in {".md", ".jsonl"}:
            raise ValueError(f"Formato não permitido na exportação PPO: {path.name}")
        digest = hashlib.sha256()
        size_bytes = 0
        with path.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
                size_bytes += len(chunk)
        item = {
            "path": path.relative_to(export_dir).as_posix(),
            "size_bytes": size_bytes,
            "sha256": digest.hexdigest(),
        }
        if suffix == ".jsonl":
            # This is the sole raw PPO artifact explicitly approved for Git versioning.
            with path.open("rb") as stream:
                record_count = sum(1 for _ in stream)
            artifact = {**item, "record_count": record_count}
            if path.name == "ppo_decision_logits.jsonl":
                versioned_artifacts.append({**artifact, "storage": "versioned"})
            else:
                local_artifacts.append({**artifact, "storage": "local_only"})
        else:
            published_files.append(item)

    if not published_files and not versioned_artifacts and not local_artifacts:
        raise ValueError("A exportação PPO não produziu artefatos.")
    published_bytes = sum(item["size_bytes"] for item in published_files)
    versioned_bytes = sum(item["size_bytes"] for item in versioned_artifacts)
    local_bytes = sum(item["size_bytes"] for item in local_artifacts)
    lines = [
        "# Manifesto da exportação PPO",
        "",
        f"- Arquivos Markdown versionáveis: {len(published_files)}",
        f"- Tamanho Markdown versionável: {published_bytes} bytes",
        f"- Evidências brutas PPO versionáveis: {len(versioned_artifacts)}",
        f"- Tamanho das evidências PPO versionáveis: {versioned_bytes} bytes",
        "- Formato de publicação: Markdown + ppo_decision_logits.jsonl; CSV intermediário não é publicado.",
        "- O JSONL PPO contém logits/máscaras brutos e deve ser versionado junto com os relatórios.",
        "- Schema, cobertura e limitações: ppo_decision_logits.md.",
        "",
        "| Relatório Markdown | Bytes | SHA-256 |",
        "|---|---:|---|",
    ]
    lines.extend(
        f"| {item['path']} | {item['size_bytes']} | {item['sha256']} |"
        for item in published_files
    )
    lines.extend([
        "",
        "## Evidências PPO brutas versionáveis",
        "",
        "| Artefato | Registros | Bytes | SHA-256 |",
        "|---|---:|---:|---|",
    ])
    lines.extend(
        f"| {item['path']} | {item['record_count']} | {item['size_bytes']} | {item['sha256']} |"
        for item in versioned_artifacts
    )
    lines.extend([
        "",
        "## Evidências locais não versionáveis",
        "",
        f"- Arquivos brutos: {len(local_artifacts)}",
        f"- Tamanho bruto total: {local_bytes} bytes",
        "",
        "| Artefato local | Registros | Bytes | SHA-256 |",
        "|---|---:|---:|---|",
    ])
    lines.extend(
        f"| {item['path']} | {item['record_count']} | {item['size_bytes']} | {item['sha256']} |"
        for item in local_artifacts
    )
    target = export_dir / "ppo_export_manifest.md"
    temporary = target.with_name(target.name + ".tmp")
    temporary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    temporary.replace(target)
    return {
        "file_count": len(published_files) + len(versioned_artifacts),
        "total_bytes": published_bytes + versioned_bytes,
        "files": published_files + versioned_artifacts,
        "versioned_artifacts": versioned_artifacts,
        "versioned_artifact_bytes": versioned_bytes,
        "local_artifacts": local_artifacts,
        "local_artifact_bytes": local_bytes,
    }


def _generate_ppo_export(session_root: Path, export_dir: Path) -> dict:
    """Export persisted decision-time PPO evidence; never recompute policy data."""
    export_dir.mkdir(parents=True, exist_ok=True)
    database = session_root / "viewer_session.sqlite3"
    if not database.is_file():
        (export_dir / "ppo_export_status.md").write_text(
            "# Exportação PPO indisponível\n\n"
            "- Código: `sqlite_missing`.\n- Motivo: esta sessão não possui viewer_session.sqlite3.\n"
            "- Nenhum logit, máscara ou decisão foi inferido ou reconstruído.\n"
            "- A auditoria Markdown continua válida; a cobertura PPO estruturada fica indisponível.\n",
            encoding="utf-8",
        )
        return {"status": "unavailable", "reason": "sqlite_missing",
                **_write_ppo_export_manifest(export_dir)}
    from scripts.export_ppo_decision_logits import export as export_ppo_decision_logits
    result = export_ppo_decision_logits(database, export_dir, gold_min=50.0, critical_hp=20.0)
    # The complete vector export is the approved machine-readable handoff.
    (export_dir / "ppo_decision_logits.csv").unlink(missing_ok=True)
    result.pop("csv", None)
    return {"status": "completed", **result, **_write_ppo_export_manifest(export_dir)}


def generate_complete_audit(
    session_dir: str | Path,
    *,
    progress: Callable[[str], None] | None = None,
) -> dict:
    """Run the full audit and preserve a durable, stage-by-stage trace on failure."""
    root = Path(session_dir).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Pasta da sessão não encontrada: {root}")
    audit_dir = root / "audit"
    notify = progress or (lambda _message: None)
    trace = _GenerationTrace(root)
    report: dict | None = None
    bundle: dict | None = None

    try:
        notify("Executando auditoria completa: correlação, economia, estratégia, loops e cobertura…")
        trace.set_phase("prepare_staging", "Preparando diretórios temporários.")
        with tempfile.TemporaryDirectory(prefix=".audit-build-", dir=root) as build:
            staging_dir = Path(build) / "audit"
            staging_dir.mkdir()
            staging_exports_dir = Path(build) / "audit_exports"
            staging_exports_dir.mkdir()
            with tempfile.TemporaryDirectory(prefix="tft-viewer-audit-data-") as internal:
                internal_dir = Path(internal)
                command = [
                    sys.executable,
                    str(ROOT / "scripts" / "audit_viewer_match.py"),
                    str(root),
                    "--out-dir", str(internal_dir),
                    "--markdown-dir", str(staging_dir),
                ]
                trace.set_phase(
                    "audit_subprocess",
                    "Executando scripts/audit_viewer_match.py.",
                    command=command,
                    working_directory=str(ROOT),
                    internal_output=str(internal_dir),
                )
                status_source = internal_dir / "audit_execution_status.json"
                telemetry_source = internal_dir / "audit_resource_metrics.json"
                completed = _run_audit_subprocess(
                    command,
                    cwd=ROOT,
                    telemetry_path=telemetry_source,
                    trace=trace,
                    notify=notify,
                )
                execution_status = _read_json_if_valid(status_source)
                telemetry = _read_json_if_valid(telemetry_source)
                trace.set_phase(
                    "validate_subprocess",
                    "Validando código de saída, status e telemetria.",
                    returncode=completed.returncode,
                    status_exists=status_source.is_file(),
                    telemetry_exists=telemetry_source.is_file(),
                )
                coverage_source = internal_dir / "artifact_coverage.json"

                if completed.returncode != 0 or execution_status is None:
                    reason = (
                        f"Processo auditor terminou com código {completed.returncode}."
                        if completed.returncode != 0
                        else "O auditor não produziu audit_execution_status.json válido."
                    )
                    trace.attach_process_evidence(
                        stdout=completed.stdout or "",
                        stderr=completed.stderr or "",
                        status_source=status_source,
                        telemetry_source=telemetry_source,
                        process_metadata=getattr(completed, "metadata", None),
                    )
                    raise RuntimeError(reason)

                reason = _execution_failure_reason(
                    returncode=completed.returncode,
                    execution_status=execution_status,
                    telemetry=telemetry,
                )
                if reason != "Auditoria não confirmou conclusão integral.":
                    trace.attach_process_evidence(
                        stdout=completed.stdout or "",
                        stderr=completed.stderr or "",
                        status_source=status_source,
                        telemetry_source=telemetry_source,
                        process_metadata=getattr(completed, "metadata", None),
                    )
                    raise RuntimeError(
                        "O envelope de execução não confirmou conclusão integral da auditoria. "
                        + reason
                    )
                if execution_status.get("exit_code", 0) != 0:
                    trace.attach_process_evidence(
                        stdout=completed.stdout or "",
                        stderr=completed.stderr or "",
                        status_source=status_source,
                        telemetry_source=telemetry_source,
                        process_metadata=getattr(completed, "metadata", None),
                    )
                    raise RuntimeError(
                        "A auditoria foi concluída com achados que mantêm o modo estrito bloqueado. "
                        f"exit_code={execution_status.get('exit_code')}."
                    )
                report = {
                    "execution_status": execution_status,
                    "summary": execution_status.get("summary", {}),
                    "entries_read": execution_status.get("entries_read", 0),
                    "players_seen": execution_status.get("players_seen", []),
                }


            trace.set_phase(
                "export_ppo_evidence",
                "Exportando logits, probabilidades, máscaras e reconciliação PPO do SQLite.",
                sqlite_exists=(root / "viewer_session.sqlite3").is_file(),
            )
            _preserve_local_ppo_exports(root / "audit_exports", staging_exports_dir)
            ppo_export = _generate_ppo_export(root, staging_exports_dir)

            trace.set_phase("validate_deliverables", "Validando entregáveis obrigatórios.")
            missing = [
                name for name in REQUIRED_AUDIT_OUTPUTS
                if not (staging_dir / name).is_file()
            ]
            if missing:
                trace.attach_staging_evidence(staging_dir)
                raise RuntimeError(
                    "A auditoria terminou sem todos os entregáveis obrigatórios: "
                    + ", ".join(missing)
                )

            trace.set_phase("build_bundle_manifest", "Indexando tamanhos e metadados estruturais do pacote.")
            try:
                bundle = _write_audit_bundle_manifest(staging_dir)
            except BaseException:
                trace.attach_staging_evidence(staging_dir)
                raise

            trace.set_phase("atomic_publish_local", "Substituindo os pacotes locais de auditoria e exportação.")
            exports_dir = root / "audit_exports"
            generation = uuid.uuid4().hex
            backup_audit_dir = root / f".audit-previous-{generation}"
            backup_exports_dir = root / f".audit-exports-previous-{generation}"
            published_audit = False
            published_exports = False
            try:
                if audit_dir.exists():
                    audit_dir.rename(backup_audit_dir)
                if exports_dir.exists():
                    exports_dir.rename(backup_exports_dir)
                staging_dir.rename(audit_dir)
                published_audit = True
                staging_exports_dir.rename(exports_dir)
                published_exports = True
            except Exception:
                trace.attach_staging_evidence(staging_dir)
                if published_exports and exports_dir.exists():
                    shutil.rmtree(exports_dir)
                if published_audit and audit_dir.exists():
                    shutil.rmtree(audit_dir)
                if backup_audit_dir.exists():
                    backup_audit_dir.rename(audit_dir)
                if backup_exports_dir.exists():
                    backup_exports_dir.rename(exports_dir)
                raise
            if backup_audit_dir.exists():
                shutil.rmtree(backup_audit_dir)
            if backup_exports_dir.exists():
                shutil.rmtree(backup_exports_dir)

        # Remove a structured report cache left by older audit versions.
        legacy_cache = root / ".audit_internal"
        if legacy_cache.is_dir():
            for legacy_json in legacy_cache.rglob("*.json"):
                if legacy_json.is_file() and not legacy_json.is_symlink():
                    legacy_json.unlink()
            for directory in sorted(
                (path for path in legacy_cache.rglob("*") if path.is_dir()),
                key=lambda path: len(path.parts),
                reverse=True,
            ):
                try:
                    directory.rmdir()
                except OSError:
                    pass
            try:
                legacy_cache.rmdir()
            except OSError:
                pass

        if ppo_export["status"] == "completed":
            ppo_export["jsonl"] = str(exports_dir / "ppo_decision_logits.jsonl")
            ppo_export["report"] = str(exports_dir / "ppo_decision_logits.md")

        trace.complete(
            file_count=bundle["file_count"],
            total_bytes=bundle["total_bytes"],
            audit_dir=str(audit_dir),
            ppo_export_status=ppo_export["status"],
            ppo_export_file_count=ppo_export["file_count"],
            ppo_export_dir=str(root / "audit_exports"),
        )
        notify(
            f"Auditoria completa: {bundle['file_count']} relatórios Markdown; "
            f"exportação PPO {ppo_export['status']} com {ppo_export['file_count']} arquivos."
        )
        return {
            "audit_dir": str(audit_dir),
            "export_dir": str(root / "audit_exports"),
            "ppo_export": ppo_export,
            "report": report,
            "report_path": None,
            "file_count": bundle["file_count"],
            "total_bytes": bundle["total_bytes"],
            "required_outputs": list(REQUIRED_AUDIT_OUTPUTS),
            "execution_status": report["execution_status"],
            "summary": report.get("summary", {}),
            "diagnostics": str(trace.root / "generation_trace.md"),
        }
    except BaseException as exc:
        trace.attach_pipeline_traceback(traceback.format_exc())
        failure_dir = trace.fail(exc)
        notify(
            "Falha na geração da auditoria. Diagnóstico preservado em "
            f"{failure_dir}. Fase: {trace.phase}. Erro: {type(exc).__name__}: {exc}"
        )
        raise RuntimeError(
            f"{exc}\nDiagnóstico persistido: {failure_dir / 'generation_trace.md'}"
        ) from exc
