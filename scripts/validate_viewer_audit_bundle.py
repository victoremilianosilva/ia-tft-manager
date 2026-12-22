"""Validate Viewer audit bundle integrity and benchmark a reproducible audit run.

The tool is deliberately offline and opt-in: it never runs during Viewer inference.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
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
    if not manifest_path.is_file() or manifest_path.is_symlink():
        return {"ok": False, "errors": [f"manifest missing or unsafe: {MANIFEST_NAME}"], "checked_files": 0}
    try:
        text = manifest_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return {
            "ok": False,
            "errors": [f"cannot read manifest: {type(exc).__name__}: {exc}"],
            "checked_files": 0,
        }
    entries = MANIFEST_ROW.findall(text)
    errors: list[str] = []
    seen: set[str] = set()
    for relative, expected_size, expected_digest in entries:
        if relative in seen:
            errors.append(f"duplicate manifest entry: {relative}")
            continue
        seen.add(relative)
        raw_target = audit_dir / relative
        try:
            target = raw_target.resolve()
            target.relative_to(audit_dir.resolve())
        except (OSError, RuntimeError):
            errors.append(f"unsafe manifest path: {relative}")
            continue
        except ValueError:
            errors.append(f"manifest path escapes audit bundle: {relative}")
            continue
        current = raw_target
        unsafe_symlink = False
        while current != audit_dir and current != current.parent:
            if current.is_symlink():
                unsafe_symlink = True
                break
            current = current.parent
        if unsafe_symlink or not target.is_file():
            errors.append(f"missing or unsafe manifest file: {relative}")
            continue
        if target.suffix.casefold() != ".md":
            errors.append(f"non-Markdown manifest entry: {relative}")
            continue
        try:
            size, digest = canonical_markdown_digest(target)
        except (OSError, UnicodeError) as exc:
            errors.append(f"cannot hash manifest file {relative}: {type(exc).__name__}: {exc}")
            continue
        if size != int(expected_size):
            errors.append(f"canonical size mismatch: {relative} expected={expected_size} actual={size}")
        if digest != expected_digest:
            errors.append(f"canonical SHA-256 mismatch: {relative}")
    if not entries:
        errors.append("manifest contains no file entries")

    # Reject unexpected files/symlinks and check Markdown links in a streaming pass.
    all_paths = sorted(audit_dir.rglob("*"))
    for path in all_paths:
        if path.is_symlink():
            errors.append(f"symlink is not allowed in audit bundle: {path.relative_to(audit_dir)}")
        elif path.is_file() and path.name != MANIFEST_NAME and path.suffix.casefold() != ".md":
            errors.append(f"non-Markdown file in audit bundle: {path.relative_to(audit_dir)}")
    markdown_files = [path for path in all_paths if path.is_file() and path.suffix.casefold() == ".md"]
    for source in markdown_files:
        if source.is_symlink():
            errors.append(f"symlink report is not allowed: {source.relative_to(audit_dir)}")
            continue
        try:
            with source.open("r", encoding="utf-8") as stream:
                for line in stream:
                    for destination in MARKDOWN_LINK.findall(line):
                        destination = destination.split("#", 1)[0].strip()
                        if not destination or destination.startswith(("http://", "https://", "mailto:")):
                            continue
                        try:
                            target = (source.parent / destination).resolve()
                        except (OSError, RuntimeError):
                            errors.append(f"unsafe internal link: {source.relative_to(audit_dir)} -> {destination}")
                            continue
                        try:
                            target.relative_to(audit_dir.resolve())
                        except ValueError:
                            errors.append(f"link escapes audit bundle: {source.relative_to(audit_dir)} -> {destination}")
                            continue
                        if not target.is_file():
                            errors.append(f"broken internal link: {source.relative_to(audit_dir)} -> {destination}")
        except (OSError, UnicodeError) as exc:
            errors.append(f"cannot read Markdown report {source.relative_to(audit_dir)}: {type(exc).__name__}: {exc}")

    unmanifested = sorted(
        path.relative_to(audit_dir).as_posix()
        for path in markdown_files
        if path.name != MANIFEST_NAME and path.relative_to(audit_dir).as_posix() not in seen
    )
    errors.extend(f"unmanifested Markdown file: {relative}" for relative in unmanifested)
    return {"ok": not errors, "errors": errors, "checked_files": len(entries)}


def _tail_text(stream, limit: int = 4000) -> str:
    stream.flush()
    stream.seek(0, os.SEEK_END)
    size = stream.tell()
    stream.seek(max(0, size - limit), os.SEEK_SET)
    return stream.read(limit).decode("utf-8", errors="replace")


def _load_resource_telemetry(output_dir: Path) -> dict[str, Any]:
    candidates = (
        output_dir / "audit_resource_metrics.json",
        output_dir / ".audit_internal" / "audit_resource_metrics.json",
    )
    for path in candidates:
        if not path.is_file():
            continue
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError):
            continue
        if isinstance(value, dict):
            return value
    return {}


def _resolve_benchmark_command(command: list[str]) -> list[str]:
    """Bind generic Python launchers to the interpreter running this validator."""
    if not command:
        raise ValueError("benchmark command cannot be empty")
    executable = Path(command[0]).name.casefold()
    if executable in {"python", "python.exe"}:
        return [sys.executable, *command[1:]]
    return list(command)


def benchmark(command: list[str], *, cwd: Path, output_dir: Path) -> dict[str, Any]:
    """Run one audit command with bounded output capture and report available stage telemetry."""
    resolved_command = _resolve_benchmark_command(command)
    output_dir.mkdir(parents=True, exist_ok=True)
    peak_rss_bytes = None
    peak_rss_method = "unavailable"
    started = time.perf_counter()
    with tempfile.TemporaryFile(mode="w+b") as stdout_file, tempfile.TemporaryFile(mode="w+b") as stderr_file:
        process = subprocess.Popen(
            resolved_command, cwd=cwd, stdout=stdout_file, stderr=stderr_file
        )
        memory_reader = None
        try:
            import psutil  # type: ignore[import-not-found]
            memory_reader = psutil.Process(process.pid)
            peak_rss_method = "psutil_sampled_peak_working_set" if os.name == "nt" else "psutil_sampled_rss"
        except (ImportError, OSError, AttributeError):
            memory_reader = None

        while process.poll() is None:
            if memory_reader is not None:
                try:
                    info = memory_reader.memory_info()
                    sample = getattr(info, "peak_wset", None) if os.name == "nt" else info.rss
                    if sample is None:
                        sample = info.rss
                        peak_rss_method = "psutil_sampled_rss"
                    peak_rss_bytes = max(int(sample), peak_rss_bytes or 0)
                except Exception:
                    memory_reader = None
                    peak_rss_method = "unavailable"
            time.sleep(0.05)
        exit_code = int(process.returncode or 0)
        if memory_reader is not None:
            try:
                info = memory_reader.memory_info()
                sample = getattr(info, "peak_wset", None) if os.name == "nt" else info.rss
                if sample is None:
                    sample = info.rss
                    peak_rss_method = "psutil_sampled_rss"
                peak_rss_bytes = max(int(sample), peak_rss_bytes or 0)
            except Exception:
                pass
        stdout_tail = _tail_text(stdout_file)
        stderr_tail = _tail_text(stderr_file)
    elapsed = time.perf_counter() - started

    output_file_count = 0
    output_bytes = 0
    for path in output_dir.rglob("*"):
        if path.is_file() and not path.is_symlink():
            output_file_count += 1
            output_bytes += path.stat().st_size

    telemetry = _load_resource_telemetry(output_dir)
    stages = []
    stage_record_operations = 0
    for stage in telemetry.get("stages", []) if isinstance(telemetry.get("stages"), list) else []:
        if not isinstance(stage, dict):
            continue
        duration = stage.get("duration_seconds")
        records = stage.get("records_processed")
        throughput = (
            round(float(records) / float(duration), 3)
            if isinstance(records, (int, float)) and isinstance(duration, (int, float))
            and duration > 0 else None
        )
        if isinstance(records, (int, float)):
            stage_record_operations += int(records)
        stages.append({
            "name": stage.get("name"),
            "status": stage.get("status"),
            "duration_seconds": duration,
            "cpu_seconds": stage.get("cpu_seconds"),
            "cpu_to_wall_ratio": stage.get("cpu_to_wall_ratio"),
            "records_processed": records,
            "records_per_second": throughput,
            "input_file_count": stage.get("input_file_count"),
            "input_bytes": stage.get("input_bytes"),
            "checkpoint_hit": stage.get("checkpoint_hit"),
            "file_profiles": stage.get("file_profiles"),
        })
    return {
        "command": list(resolved_command),
        "working_directory": str(cwd.resolve()),
        "output_directory": str(output_dir.resolve()),
        "platform": platform.platform(),
        "python_version": sys.version.split()[0],
        "exit_code": exit_code,
        "duration_seconds": round(elapsed, 3),
        "output_file_count": output_file_count,
        "output_bytes": output_bytes,
        "process_peak_rss_bytes": peak_rss_bytes,
        "process_peak_rss_method": peak_rss_method,
        "telemetry_peak_rss_bytes": telemetry.get("observed_process_peak_rss_bytes"),
        "stage_record_operations": stage_record_operations,
        "stage_record_operations_per_second": (
            round(stage_record_operations / elapsed, 3) if elapsed > 0 else None
        ),
        "stages": stages,
        "telemetry_complete": telemetry.get("complete"),
        "stdout_tail": stdout_tail,
        "stderr_tail": stderr_tail,
    }


def parse_generation_trace(path: Path) -> dict[str, Any]:
    """Read historical Viewer generation timings from the compact Markdown trace."""
    content = path.read_text(encoding="utf-8")
    total_match = re.search(r"(?m)^- Duração:\s*([0-9]+(?:\.[0-9]+)?)\s*s\s*$", content)
    if total_match is None:
        raise ValueError("generation trace does not contain total duration")
    lines = content.splitlines()
    stages = []
    for index, line in enumerate(lines):
        match = re.search(r"Etapa concluída:\s*([a-zA-Z0-9_-]+)", line)
        if match is None:
            continue
        detail_line = lines[index + 2] if index + 2 < len(lines) else ""
        duration_match = re.search(r"""duration_seconds['"]?\s*:\s*([0-9]+(?:\.[0-9]+)?)""", detail_line)
        if duration_match is None:
            continue
        stages.append({
            "name": match.group(1),
            "duration_seconds": float(duration_match.group(1)),
        })
    return {
        "source": str(path.resolve()),
        "duration_seconds": float(total_match.group(1)),
        "stages": stages,
        "process_peak_rss_bytes": None,
        "stage_record_operations_per_second": None,
    }


def _benchmark_command_signature(command: list[str]) -> list[str]:
    """Ignore only disposable output destinations when comparing repeated runs."""
    signature = []
    skip_next = False
    output_flags = {"--out-dir", "--markdown-dir"}
    for token in command:
        if skip_next:
            signature.append("<output-path>")
            skip_next = False
            continue
        if token in output_flags:
            signature.append(token)
            skip_next = True
        elif any(token.startswith(flag + "=") for flag in output_flags):
            signature.append(token.split("=", 1)[0] + "=<output-path>")
        else:
            signature.append(token)
    return signature


def compare_with_generation_trace(current: dict[str, Any], baseline: dict[str, Any]) -> dict[str, Any]:
    baseline_stages = {
        str(stage.get("name")): stage.get("duration_seconds")
        for stage in baseline.get("stages", []) if isinstance(stage, dict)
    }
    current_stages = {
        str(stage.get("name")): stage.get("duration_seconds")
        for stage in current.get("stages", []) if isinstance(stage, dict)
    }
    stage_comparisons = {}
    for name, before in sorted(baseline_stages.items()):
        after = current_stages.get(name)
        if isinstance(before, (int, float)) and isinstance(after, (int, float)) and before != 0:
            stage_comparisons[name] = {
                "baseline_seconds": before,
                "current_seconds": after,
                "delta_percent": round((after - before) / abs(before) * 100.0, 3),
            }
    before_total = baseline.get("duration_seconds")
    after_total = current.get("duration_seconds")
    total = {
        "baseline_seconds": before_total,
        "current_seconds": after_total,
        "delta_percent": (
            round((after_total - before_total) / abs(before_total) * 100.0, 3)
            if isinstance(before_total, (int, float))
            and isinstance(after_total, (int, float)) and before_total != 0 else None
        ),
    }
    return {
        "baseline_source": baseline.get("source"),
        "total_duration": total,
        "stage_durations": stage_comparisons,
        "memory_comparison": "unavailable_in_historical_generation_trace",
        "interpretation": (
            "Historical total/stage timings are compared. The historical total includes Viewer staging/publication, "
            "while this command benchmarks the audit subprocess; treat total delta as approximate and stage deltas as the stronger comparison. "
            "The old trace has no peak RSS or per-stage throughput; compare those metrics only against a newer JSON benchmark baseline."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-dir", type=Path, help="validate an existing Markdown audit bundle")
    parser.add_argument("--benchmark-command", nargs=argparse.REMAINDER,
                        help="optional command to benchmark; pass arguments after this option")
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    parser.add_argument("--output-dir", type=Path, help="bundle directory to measure after benchmark")
    parser.add_argument("--json-out", type=Path, help="write machine-readable results")
    parser.add_argument(
        "--compare-json", type=Path,
        help="compare this benchmark with a prior JSON result from the same command/session/environment",
    )
    parser.add_argument(
        "--baseline-trace", type=Path,
        help="compare against an existing audit_generation_diagnostics generation_trace.md",
    )
    args = parser.parse_args()
    result: dict[str, Any] = {}
    if args.audit_dir:
        result["integrity"] = validate_bundle(args.audit_dir.resolve())
    if args.benchmark_command:
        if not args.output_dir:
            parser.error("--output-dir is required with --benchmark-command")
        result["benchmark"] = benchmark(args.benchmark_command, cwd=args.cwd, output_dir=args.output_dir.resolve())
    if args.compare_json and args.baseline_trace:
        parser.error("use only one of --compare-json or --baseline-trace")
    if args.baseline_trace:
        try:
            if "benchmark" not in result:
                raise ValueError("--baseline-trace requires --benchmark-command")
            baseline = parse_generation_trace(args.baseline_trace)
            result["comparison"] = compare_with_generation_trace(result["benchmark"], baseline)
        except (OSError, UnicodeError, ValueError) as exc:
            parser.error(f"não foi possível ler baseline de geração: {exc}")
    if args.compare_json:
        try:
            baseline_document = json.loads(args.compare_json.read_text(encoding="utf-8"))
            baseline = baseline_document.get("benchmark", baseline_document)
            current = result.get("benchmark")
            if not isinstance(baseline, dict) or not isinstance(current, dict):
                raise ValueError("baseline/current JSON does not contain benchmark metrics")
            same_setup = (
                _benchmark_command_signature(baseline.get("command", []))
                == _benchmark_command_signature(current.get("command", []))
                and all(
                    baseline.get(key) == current.get(key)
                    for key in ("working_directory", "platform", "python_version")
                )
            )
            comparisons = {}
            for key in ("duration_seconds", "process_peak_rss_bytes", "telemetry_peak_rss_bytes",
                        "output_bytes", "stage_record_operations_per_second"):
                before, after = baseline.get(key), current.get(key)
                if isinstance(before, (int, float)) and isinstance(after, (int, float)) and before != 0:
                    comparisons[key] = {
                        "baseline": before,
                        "current": after,
                        "delta_percent": round((after - before) / abs(before) * 100.0, 3),
                    }
                else:
                    comparisons[key] = {"baseline": before, "current": after, "delta_percent": None}
            result["comparison"] = {
                "same_command_environment": same_setup,
                "baseline_file": str(args.compare_json.resolve()),
                "metrics": comparisons,
                "interpretation": (
                    "Comparação de mesma configuração declarada; confirme que a sessão de entrada e o estado do cache também são equivalentes."
                    if same_setup else
                    "Configuração diferente; diferenças não devem ser interpretadas como regressão causal."
                ),
            }
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError, TypeError) as exc:
            parser.error(f"não foi possível comparar benchmark: {exc}")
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
