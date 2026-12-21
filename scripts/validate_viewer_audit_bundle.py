"""Validate Viewer audit bundle integrity and benchmark a reproducible audit run.

The tool is deliberately offline and opt-in: it never runs during Viewer inference.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


MANIFEST_NAME = "audit_bundle_manifest.md"
MANIFEST_ROW = re.compile(r"^\|\s*(.+?)\s*\|\s*(\d+)\s*\|\s*([0-9a-f]{64})\s*\|", re.MULTILINE)
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def canonical_markdown_digest(path: Path) -> tuple[int, str]:
    """Hash UTF-8 text with universal newline normalization, in bounded chunks."""
    digest = hashlib.sha256()
    size = 0
    with path.open("r", encoding="utf-8", newline=None) as stream:
        while chunk := stream.read(1024 * 1024):
            encoded = chunk.encode("utf-8")
            digest.update(encoded)
            size += len(encoded)
    return size, digest.hexdigest()


def validate_bundle(audit_dir: Path) -> dict[str, Any]:
    manifest_path = audit_dir / MANIFEST_NAME
    if not manifest_path.is_file():
        return {"ok": False, "errors": [f"manifest missing: {MANIFEST_NAME}"], "checked_files": 0}
    text = manifest_path.read_text(encoding="utf-8")
    entries = MANIFEST_ROW.findall(text)
    errors: list[str] = []
    seen: set[str] = set()
    for relative, expected_size, expected_digest in entries:
        if relative in seen:
            errors.append(f"duplicate manifest entry: {relative}")
            continue
        seen.add(relative)
        target = audit_dir / relative
        if not target.is_file() or target.is_symlink():
            errors.append(f"missing or unsafe manifest file: {relative}")
            continue
        size, digest = canonical_markdown_digest(target)
        if size != int(expected_size):
            errors.append(f"canonical size mismatch: {relative} expected={expected_size} actual={size}")
        if digest != expected_digest:
            errors.append(f"canonical SHA-256 mismatch: {relative}")
    if not entries:
        errors.append("manifest contains no file entries")

    # Check relative Markdown links, excluding URL, mailto, and fragment-only links.
    for source in sorted(audit_dir.rglob("*.md")):
        if source.is_symlink():
            errors.append(f"symlink report is not allowed: {source.relative_to(audit_dir)}")
            continue
        for destination in MARKDOWN_LINK.findall(source.read_text(encoding="utf-8")):
            destination = destination.split("#", 1)[0].strip()
            if not destination or destination.startswith(("http://", "https://", "mailto:")):
                continue
            target = (source.parent / destination).resolve()
            try:
                target.relative_to(audit_dir.resolve())
            except ValueError:
                errors.append(f"link escapes audit bundle: {source.relative_to(audit_dir)} -> {destination}")
                continue
            if not target.is_file():
                errors.append(f"broken internal link: {source.relative_to(audit_dir)} -> {destination}")
    return {"ok": not errors, "errors": errors, "checked_files": len(entries)}


def benchmark(command: list[str], *, cwd: Path, output_dir: Path) -> dict[str, Any]:
    """Run an audit command once and capture coarse, reproducible wall/volume metrics."""
    started = time.perf_counter()
    completed = subprocess.run(command, cwd=cwd, check=False, capture_output=True, text=True)
    elapsed = time.perf_counter() - started
    files = [path for path in output_dir.rglob("*") if path.is_file() and not path.is_symlink()]
    output_bytes = sum(path.stat().st_size for path in files)
    return {
        "exit_code": completed.returncode,
        "duration_seconds": round(elapsed, 3),
        "output_file_count": len(files),
        "output_bytes": output_bytes,
        "stdout_tail": completed.stdout[-4000:],
        "stderr_tail": completed.stderr[-4000:],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-dir", type=Path, help="validate an existing Markdown audit bundle")
    parser.add_argument("--benchmark-command", nargs=argparse.REMAINDER,
                        help="optional command to benchmark; pass arguments after this option")
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    parser.add_argument("--output-dir", type=Path, help="bundle directory to measure after benchmark")
    parser.add_argument("--json-out", type=Path, help="write machine-readable results")
    args = parser.parse_args()
    result: dict[str, Any] = {}
    if args.audit_dir:
        result["integrity"] = validate_bundle(args.audit_dir.resolve())
    if args.benchmark_command:
        if not args.output_dir:
            parser.error("--output-dir is required with --benchmark-command")
        result["benchmark"] = benchmark(args.benchmark_command, cwd=args.cwd, output_dir=args.output_dir.resolve())
    if not result:
        parser.error("provide --audit-dir and/or --benchmark-command")
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    return 0 if result.get("integrity", {}).get("ok", True) and result.get("benchmark", {}).get("exit_code", 0) == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
