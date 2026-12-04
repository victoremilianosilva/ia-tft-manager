"""Safe hand-off validation for the Viewer audit subprocess report."""
from __future__ import annotations

import json
from pathlib import Path


def _process_diagnostics(stdout: str, stderr: str) -> str:
    details = []
    if stderr and stderr.strip():
        details.append("stderr:\\n" + stderr.strip()[-6000:])
    if stdout and stdout.strip():
        details.append("stdout:\\n" + stdout.strip()[-6000:])
    return "\\n\\n".join(details) or "O processo não forneceu detalhes adicionais."


def load_audit_report(
    report_path: Path,
    *,
    returncode: int,
    stdout: str = "",
    stderr: str = "",
) -> dict:
    """Load a successful, non-empty JSON object from the audit subprocess."""
    report_path = Path(report_path)
    diagnostics = _process_diagnostics(stdout, stderr)

    if returncode != 0:
        raise RuntimeError(
            f"O auditor terminou com código {returncode}; o relatório não será carregado.\\n{diagnostics}"
        )
    if not report_path.is_file():
        raise RuntimeError(
            f"O auditor terminou sem criar o relatório estruturado: {report_path}.\\n{diagnostics}"
        )

    try:
        raw = report_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(
            f"Não foi possível ler o relatório estruturado {report_path}: {exc}.\\n{diagnostics}"
        ) from exc

    if not raw.strip():
        raise RuntimeError(
            f"O auditor criou um relatório JSON vazio: {report_path}. "
            "A geração não produziu conteúdo estruturado.\\n"
            f"{diagnostics}"
        )

    try:
        report = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"O auditor gerou JSON inválido em {report_path} "
            f"(linha {exc.lineno}, coluna {exc.colno}): {exc.msg}.\\n{diagnostics}"
        ) from exc

    if not isinstance(report, dict):
        raise RuntimeError(
            f"O relatório estruturado precisa ser um objeto JSON, mas recebeu "
            f"{type(report).__name__}: {report_path}.\\n{diagnostics}"
        )
    return report
