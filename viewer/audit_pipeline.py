"""Generate the complete, publishable audit bundle for one finalized Viewer session."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_AUDIT_OUTPUTS = (
    "audit_report.json",
    "artifact_coverage.json",
    "behavioral_report.json",
    "audit_qualidade_partida.md",
    "audit_qualidade_partida.html",
)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_audit_bundle_manifest(audit_dir: Path) -> dict:
    files = []
    for path in sorted(audit_dir.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Link simbólico não permitido no pacote de auditoria: {path}")
        if not path.is_file() or path.name == "audit_bundle_manifest.json":
            continue
        relative = path.relative_to(audit_dir).as_posix()
        if path.name.endswith((".tmp", ".temp")):
            raise ValueError(f"Arquivo temporário encontrado no pacote de auditoria: {relative}")
        files.append({
            "path": relative,
            "size_bytes": path.stat().st_size,
            "sha256": _sha256_file(path),
        })
    if not files:
        raise ValueError("A auditoria não produziu arquivos para publicação.")
    manifest = {
        "schema_version": 1,
        "format": "tft_viewer_complete_audit_bundle",
        "file_count": len(files),
        "total_bytes": sum(item["size_bytes"] for item in files),
        "files": files,
    }
    target = audit_dir / "audit_bundle_manifest.json"
    temporary = target.with_name(target.name + ".tmp")
    temporary.write_text(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(target)
    return manifest


def generate_complete_audit(
    session_dir: str | Path,
    *,
    progress: Callable[[str], None] | None = None,
) -> dict:
    """Run the same full audit used by the Audit window and persist every deliverable."""
    root = Path(session_dir).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Pasta da sessão não encontrada: {root}")
    audit_dir = root / "audit"
    notify = progress or (lambda _message: None)

    notify("Executando auditoria completa: correlação, economia, estratégia, loops e cobertura…")
    with tempfile.TemporaryDirectory(prefix=".audit-build-", dir=root) as build:
        staging_dir = Path(build) / "audit"
        staging_dir.mkdir()
        with tempfile.TemporaryDirectory(prefix="tft-viewer-audit-data-") as internal:
            internal_dir = Path(internal)
            command = [
                sys.executable,
                str(ROOT / "scripts" / "audit_viewer_match.py"),
                str(root),
                "--out-dir", str(internal_dir),
                "--markdown-dir", str(staging_dir),
            ]
            completed = subprocess.run(
                command,
                cwd=ROOT,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            report_source = internal_dir / "audit_report.json"
            if not report_source.is_file():
                details = (completed.stderr or completed.stdout or "").strip()
                raise RuntimeError(
                    "A auditoria não gerou audit_report.json."
                    + (f"\\n{details[-6000:]}" if details else "")
                )
            report = json.loads(report_source.read_text(encoding="utf-8"))
            status = report.get("execution_status") or {}
            if status.get("status") != "completed" or status.get("complete") is not True:
                raise RuntimeError("O relatório estruturado não confirmou conclusão integral da auditoria.")
            shutil.copy2(report_source, staging_dir / "audit_report.json")
            coverage_source = internal_dir / "artifact_coverage.json"
            if coverage_source.is_file():
                shutil.copy2(coverage_source, staging_dir / "artifact_coverage.json")
            if completed.returncode != 0:
                details = (completed.stderr or completed.stdout or "").strip()
                raise RuntimeError(
                    f"A auditoria terminou com código {completed.returncode}."
                    + (f"\\n{details[-6000:]}" if details else "")
                )

        missing = [
            name for name in REQUIRED_AUDIT_OUTPUTS
            if not (staging_dir / name).is_file()
        ]
        if missing:
            raise RuntimeError(
                "A auditoria terminou sem todos os entregáveis obrigatórios: "
                + ", ".join(missing)
            )
        bundle = _write_audit_bundle_manifest(staging_dir)

        # Swap only after the new report set is complete and hashed. Old chapters
        # cannot leak into a later snapshot, and a failed build leaves the previous
        # complete audit directory untouched.
        backup_dir = root / f".audit-previous-{uuid.uuid4().hex}"
        if audit_dir.exists():
            audit_dir.rename(backup_dir)
        try:
            staging_dir.rename(audit_dir)
        except Exception:
            if backup_dir.exists() and not audit_dir.exists():
                backup_dir.rename(audit_dir)
            raise
        if backup_dir.exists():
            shutil.rmtree(backup_dir)
    notify(
        f"Auditoria completa gerada: {bundle['file_count']} arquivos, "
        f"{bundle['total_bytes']} bytes de relatórios e evidências."
    )
    return {
        "audit_dir": str(audit_dir),
        "file_count": bundle["file_count"],
        "total_bytes": bundle["total_bytes"],
        "required_outputs": list(REQUIRED_AUDIT_OUTPUTS),
        "execution_status": report["execution_status"],
        "summary": report.get("summary", {}),
    }
