"""Evidence-based coverage audit for Viewer session artifacts.

This module inventories the session closure and recursively profiles JSON fields.
It deliberately distinguishes discovery/parsing from proven field-level analysis:
a reader being invoked does not prove every field influenced a report.
"""
from __future__ import annotations

from collections import Counter
import ast
import json
import re
from pathlib import Path
from typing import Any, Iterable


COVERAGE_SCHEMA_VERSION = 1

# These are explicit pipeline contracts, not guesses based on filenames alone.
ARTIFACT_CONSUMERS = {
    "metadata.json": {
        "reader": "scripts.audit_viewer_match.main",
        "reports": ["session_metadata", "audit_integridade_artefatos.md"],
        "required": True,
    },
    "viewer_artifacts.manifest.json": {
        "reader": "viewer.partitioned_artifacts.validate_session_artifact_manifest",
        "reports": ["audit_integridade_artefatos.md"],
        "required": True,
    },
    "decision_context.jsonl": {
        "reader": "scripts.audit_viewer_match.build_decision_context_audit",
        "reports": ["audit_contexto_ia.md", "audit_action_evaluator_por_decisao.md"],
        "required": False,
    },
    "composition_diagnostics.jsonl": {
        "reader": "viewer.composition_diagnostics.load_diagnostic_jsonl",
        "reports": ["audit_composition_intelligence.md", "audit_sessao_integrado.md"],
        "required": False,
    },
    "strategic_direction_pivot.jsonl": {
        "reader": "viewer.strategic_direction_pivot_audit.load_direction_pivot_jsonl",
        "reports": ["audit_direcao_pivot.md"],
        "required": False,
    },
}

PLAYER_REPORTS = [
    "audit_report.md", "audit_report_completo.md", "audit_economia.md",
    "audit_action_evaluator_por_decisao.md", "audit_sessao_integrado.md",
]


def _artifact_contract(name: str) -> dict[str, Any]:
    if name in ARTIFACT_CONSUMERS:
        return ARTIFACT_CONSUMERS[name]
    if name.startswith("player_") and name.endswith(("_log.json", "_log.tft")):
        return {
            "reader": "scripts.audit_viewer_match.audit_session_inputs",
            "reports": PLAYER_REPORTS,
            "required": False,
        }
    if name.endswith(".manifest.json"):
        return {
            "reader": "viewer.partitioned_artifacts manifest reader",
            "reports": ["audit_integridade_artefatos.md"],
            "required": False,
        }
    return {"reader": None, "reports": [], "required": False}


def _walk_fields(value: Any, prefix: str = "$"):
    if isinstance(value, dict):
        if not value:
            yield prefix, "object", True
        for key, child in value.items():
            path = f"{prefix}.{key}"
            yield path, _value_type(child), child is None
            yield from _walk_fields(child, path)
    elif isinstance(value, list):
        if not value:
            yield f"{prefix}[]", "array", False
        for child in value:
            yield from _walk_fields(child, f"{prefix}[]")


def _value_type(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, dict):
        return "object"
    if isinstance(value, list):
        return "array"
    return type(value).__name__


def _field_destination(artifact_name: str, field_path: str) -> str | None:
    """Return a named report destination only where the pipeline has a contract."""
    if artifact_name == "metadata.json":
        return "session_metadata / termination / match identity"
    if artifact_name == "viewer_artifacts.manifest.json":
        return "artifact integrity and publication closure"
    if artifact_name.startswith("player_"):
        if any(token in field_path.lower() for token in (
            "action", "reward", "state", "gold", "shop", "purchase", "unit",
            "board", "bench", "round", "hp", "placement", "item", "xp",
        )):
            return "player timeline and behavioral/economic reports (field-level use not yet proven)"
        return None
    if artifact_name == "decision_context.jsonl":
        if any(token in field_path.lower() for token in (
            "observation", "semantic", "mask", "action", "identity", "evaluator",
            "composition", "economic", "planner", "reward", "state", "sequence",
        )):
            return "decision-context / PPO × Evaluator correlation reports (field-level use not yet proven)"
        return None
    if artifact_name == "composition_diagnostics.jsonl":
        if any(token in field_path.lower() for token in (
            "identity", "evidence", "candidate", "recommend", "composition",
            "planner", "economic", "unit", "sequence", "quality", "status",
        )):
            return "Composition Intelligence and integrated audit (field-level use not yet proven)"
        return None
    if artifact_name == "strategic_direction_pivot.jsonl":
        if any(token in field_path.lower() for token in (
            "identity", "phase", "pivot", "direction", "candidate", "reason",
            "sequence", "status", "decision",
        )):
            return "strategic direction/pivot report (field-level use not yet proven)"
        return None
    return None


def _iter_json_records(path: Path, session_root: Path) -> Iterable[tuple[str, Any]]:
    """Yield logical JSON records without reconstructing a partitioned document."""
    manifest_path = path.with_name(path.name + ".manifest.json")
    if not manifest_path.is_file() and path.suffix.lower() == ".jsonl":
        manifest_path = path.with_name(path.stem + ".manifest.json")
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        fmt = manifest.get("format")
        if fmt == "tft_player_json_partitions":
            for part in manifest.get("parts", []):
                part_path = session_root / str(part["path"])
                with part_path.open("r", encoding="utf-8") as stream:
                    for line_number, line in enumerate(stream, 1):
                        if not line.strip():
                            continue
                        record = json.loads(line)
                        if record.get("record_type") == "document_metadata":
                            yield f"{part_path.name}:{line_number}", record.get("document", {})
                        elif record.get("record_type") == "entry":
                            yield f"{part_path.name}:{line_number}", record.get("entry", {})
            return
        if fmt == "partitioned_jsonl":
            for part in manifest.get("parts", []):
                part_path = session_root / str(part["path"])
                with part_path.open("r", encoding="utf-8") as stream:
                    for line_number, line in enumerate(stream, 1):
                        if line.strip():
                            yield f"{part_path.name}:{line_number}", json.loads(line)
            return
    if path.suffix.lower() == ".jsonl":
        with path.open("r", encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                if line.strip():
                    yield f"{path.name}:{line_number}", json.loads(line)
        return
    with path.open("r", encoding="utf-8-sig") as stream:
        document = json.load(stream)
    if isinstance(document, dict) and isinstance(document.get("entries"), list):
        metadata = {key: value for key, value in document.items() if key != "entries"}
        yield f"{path.name}:metadata", metadata
        for index, entry in enumerate(document.get("entries", []), 1):
            yield f"{path.name}:entry-{index}", entry
        return
    yield path.name, document


def _collect_static_field_references(repository_root: Path) -> dict[str, list[str]]:
    """Find literal mapping-key reads in the audit code; this is static evidence only."""
    candidates = []
    scripts = repository_root / "scripts"
    viewer = repository_root / "viewer"
    if viewer.is_dir():
        for name in (
            "integrated_audit.py", "composition_diagnostics.py",
            "strategic_direction_pivot_audit.py", "partitioned_artifacts.py",
            "audit_report_io.py",
        ):
            candidate = viewer / name
            if candidate.is_file():
                candidates.append(candidate)
    if scripts.is_dir():
        candidates.extend(scripts.glob("audit*.py"))
        candidate = scripts / "strategic_economic_comparison.py"
        if candidate.is_file():
            candidates.append(candidate)
    references: dict[str, set[str]] = {}
    for source in sorted(set(candidates)):
        try:
            tree = ast.parse(source.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, SyntaxError):
            continue
        function_stack: list[str] = []

        class KeyReadVisitor(ast.NodeVisitor):
            def visit_FunctionDef(self, node):
                function_stack.append(node.name)
                self.generic_visit(node)
                function_stack.pop()

            visit_AsyncFunctionDef = visit_FunctionDef

            def _record(self, key):
                if isinstance(key, str):
                    owner = f"{source.relative_to(repository_root).as_posix()}::{function_stack[-1] if function_stack else '<module>'}"
                    references.setdefault(key, set()).add(owner)

            def visit_Call(self, node):
                if isinstance(node.func, ast.Attribute) and node.func.attr in {"get", "pop", "setdefault"} and node.args:
                    first = node.args[0]
                    if isinstance(first, ast.Constant):
                        self._record(first.value)
                self.generic_visit(node)

            def visit_Subscript(self, node):
                key = node.slice
                if isinstance(key, ast.Constant):
                    self._record(key.value)
                self.generic_visit(node)

        KeyReadVisitor().visit(tree)
    return {key: sorted(values) for key, values in references.items()}


def _sidecar_manifest_path(path: Path) -> Path:
    candidate = path.with_name(path.name + ".manifest.json")
    if not candidate.is_file() and path.suffix.lower() == ".jsonl":
        candidate = path.with_name(path.stem + ".manifest.json")
    return candidate


def _profile_json_artifact(
    path: Path, session_root: Path, static_references: dict[str, list[str]]
) -> dict[str, Any]:
    fields: dict[str, dict[str, Any]] = {}
    record_count = 0
    parse_errors: list[dict[str, Any]] = []
    manifest_path = _sidecar_manifest_path(path)
    source_manifest = {}
    if manifest_path.is_file():
        try:
            source_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            source_manifest = {}
    expected_record_count = source_manifest.get("record_count")
    record_count_matches_manifest = (
        record_count == expected_record_count
        if isinstance(expected_record_count, int) else None
    )
    try:
        for location, record in _iter_json_records(path, session_root):
            record_count += 1
            for field_path, value_type, is_null in _walk_fields(record):
                item = fields.setdefault(field_path, {
                    "types": Counter(), "occurrences": 0, "null_count": 0,
                    "sample_locations": [],
                })
                item["types"][value_type] += 1
                item["occurrences"] += 1
                item["null_count"] += int(is_null)
                if len(item["sample_locations"]) < 3 and location not in item["sample_locations"]:
                    item["sample_locations"].append(location)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        parse_errors.append({"error": type(exc).__name__, "message": str(exc)})
    normalized = {}
    for field_path, item in sorted(fields.items()):
        leaf = field_path.rsplit(".", 1)[-1].replace("[]", "")
        code_references = static_references.get(leaf, [])
        normalized[field_path] = {
            "types": dict(item["types"]),
            "occurrences": item["occurrences"],
            "null_count": item["null_count"],
            "sample_locations": item["sample_locations"],
            "static_code_references": code_references,
            "analysis_destination": (
                _field_destination(path.name, field_path)
                or ("static audit code reference: " + "; ".join(code_references[:5]) if code_references else None)
            ),
            "consumer_mapping_status": (
                "static_reference_found" if code_references
                else "candidate_destination_only" if _field_destination(path.name, field_path)
                else "unmapped"
            ),
            "field_level_analysis_proven": False,
        }
    if isinstance(expected_record_count, int):
        record_count_matches_manifest = record_count == expected_record_count
    return {
        "record_count": record_count,
        "expected_record_count": expected_record_count,
        "record_count_matches_manifest": record_count_matches_manifest,
        "manifest_schema_version": source_manifest.get("schema_version"),
        "field_count": len(normalized),
        "fields": normalized,
        "parse_errors": parse_errors,
        "parse_status": "parsed" if not parse_errors else "partial_or_failed",
    }


def build_artifact_coverage_audit(
    session_root: str | Path, *, progress_callback=None
) -> dict[str, Any]:
    """Build a conservative coverage matrix for every root-level session artifact."""
    root = Path(session_root)
    root_manifest_path = root / "viewer_artifacts.manifest.json"
    root_manifest = None
    manifest_error = None
    if root_manifest_path.is_file():
        try:
            root_manifest = json.loads(root_manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            manifest_error = f"{type(exc).__name__}: {exc}"

    declared = {
        str(item.get("name")): item
        for item in (root_manifest or {}).get("artifacts", [])
        if isinstance(item, dict) and item.get("name")
    }
    physical = sorted(
        path for path in root.iterdir()
        if path.is_file() and path.name != "audit_report.json"
        and not ".part-" in path.name
        and not path.name.endswith((".tmp", ".pyc"))
    )
    physical_names = {path.name for path in physical}
    physical_part_names = {
        path.name for path in root.iterdir()
        if path.is_file() and ".part-" in path.name
    }
    referenced_parts = {
        str(part.get("path"))
        for item in declared.values()
        for part in item.get("parts", [])
        if isinstance(part, dict) and part.get("path")
    }
    linked_manifests = {
        str(item.get("manifest"))
        for item in declared.values()
        if isinstance(item, dict) and item.get("manifest")
    }
    orphaned_part_files = sorted(physical_part_names - referenced_parts)
    # Part files and per-stream manifests are implementation details linked
    # from a logical artifact, not independent unindexed session artifacts.
    undeclared_files = sorted(
        name for name in physical_names
        if name not in declared
        and name not in referenced_parts
        and name not in linked_manifests
        and name not in {"viewer_artifacts.manifest.json", ".DS_Store"}
    )
    missing_declared = sorted(set(declared) - physical_names)
    artifacts: dict[str, Any] = {}
    field_totals = Counter()
    unmapped_fields = []
    parse_failure_names = []
    record_count_mismatches = []
    repository_root = Path(__file__).resolve().parents[1]
    static_references = _collect_static_field_references(repository_root)

    logical_candidates = sorted(
        name for name in physical_names
        if name.endswith((".json", ".jsonl"))
        and not name.endswith(".manifest.json")
    )
    processed_records = 0
    for name in logical_candidates:
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)
        path = root / name
        contract = _artifact_contract(name)
        profile = _profile_json_artifact(path, root, static_references)
        if profile["parse_errors"]:
            parse_failure_names.append(name)
        if profile["record_count_matches_manifest"] is False:
            record_count_mismatches.append({
                "artifact": name,
                "expected": profile["expected_record_count"],
                "observed": profile["record_count"],
            })
        fields = profile["fields"]
        for field_path, field_data in fields.items():
            field_totals["observed_fields"] += 1
            destination = field_data["analysis_destination"]
            if destination is None:
                unmapped_fields.append({"artifact": name, "field": field_path})
                field_totals["unmapped_fields"] += 1
        declared_item = declared.get(name, {})
        artifacts[name] = {
            "present": True,
            "declared_in_root_manifest": name in declared,
            "manifest_complete": declared_item.get("complete"),
            "format": declared_item.get("format"),
            "reader": contract["reader"],
            "reader_execution": "executed_by_audit_pipeline" if contract["reader"] else "no_reader_mapped",
            "candidate_reports": contract["reports"],
            "field_level_analysis_proven": False,
            **profile,
        }

    for name in sorted(physical_names):
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)
        if name in artifacts or name in linked_manifests or name in referenced_parts:
            continue
        contract = _artifact_contract(name)
        artifacts[name] = {
            "present": True,
            "declared_in_root_manifest": name in declared,
            "reader": contract["reader"],
            "reader_execution": "manifest_or_text_reader" if contract["reader"] else "no_reader_mapped",
            "candidate_reports": contract["reports"],
            "field_level_analysis_proven": False,
            "format": "text_or_manifest",
        }

    expected_required = ["metadata.json", "viewer_artifacts.manifest.json"]
    # The root manifest's metadata declarations define which player logs should exist.
    metadata_path = root / "metadata.json"
    metadata = {}
    if metadata_path.is_file():
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    for key in ("player_log_files", "structured_player_log_files"):
        values = metadata.get(key, [])
        if isinstance(values, list):
            expected_required.extend(str(value) for value in values)
    if metadata.get("decision_context_file"):
        expected_required.append(str(metadata["decision_context_file"]))
    required_missing = sorted({
        name for name in expected_required if not (root / name).is_file()
    })

    artifact_rows = []
    logical_physical_names = physical_names - linked_manifests - referenced_parts - {
        "viewer_artifacts.manifest.json"
    }
    for name in sorted(set(declared) | logical_physical_names):
        item = artifacts.get(name, {})
        contract = _artifact_contract(name)
        artifact_rows.append({
            "name": name,
            "produced_or_present": name in physical_names,
            "declared": name in declared,
            "reader": item.get("reader", contract["reader"]),
            "reader_execution": item.get("reader_execution", "not_applicable"),
            "candidate_reports": item.get("candidate_reports", contract["reports"]),
            "status": (
                "present_and_declared" if name in physical_names and name in declared
                else "present_but_unindexed" if name in physical_names
                else "declared_but_missing"
            ),
        })

    consumer_without_source = sorted(
        name for name in set(declared) | set(ARTIFACT_CONSUMERS)
        if _artifact_contract(name)["reader"]
        and name not in physical_names
    )
    complete = (
        root_manifest is not None
        and manifest_error is None
        and not undeclared_files
        and not orphaned_part_files
        and not missing_declared
        and not required_missing
        and not parse_failure_names
        and not record_count_mismatches
        and not unmapped_fields
        and not consumer_without_source
    )
    return {
        "schema_version": COVERAGE_SCHEMA_VERSION,
        "status": "complete" if complete else "incomplete",
        "complete": complete,
        "completion_rule": (
            "A sessão só é completa quando o manifesto é válido, todos os artefatos "
            "presentes estão indexados, os declarados existem, os obrigatórios existem, "
            "os JSON são parseáveis e todos os campos têm destino candidato mapeado. "
            "Mapeamento de destino não prova consumo semântico do campo."
        ),
        "session_root": str(root),
        "root_manifest": {
            "present": root_manifest is not None,
            "valid_json": root_manifest is not None and manifest_error is None,
            "artifact_count_declared": len(declared),
            "error": manifest_error,
        },
        "summary": {
            "physical_file_count": len(physical_names),
            "physical_part_file_count": len(physical_part_names),
            "orphaned_part_file_count": len(orphaned_part_files),
            "declared_artifact_count": len(declared),
            "logical_json_artifact_count": len(logical_candidates),
            "observed_field_count": field_totals["observed_fields"],
            "unmapped_field_count": field_totals["unmapped_fields"],
            "undeclared_file_count": len(undeclared_files),
            "missing_declared_count": len(missing_declared),
            "required_missing_count": len(required_missing),
            "parse_failure_count": len(parse_failure_names),
            "consumer_without_source_count": len(consumer_without_source),
            "record_count_mismatch_count": len(record_count_mismatches),
            "static_field_reference_count": sum(
                1 for artifact in artifacts.values()
                for field in artifact.get("fields", {}).values()
                if field.get("static_code_references")
            ),
        },
        "undeclared_files": undeclared_files,
        "orphaned_part_files": orphaned_part_files,
        "missing_declared_artifacts": missing_declared,
        "required_missing_artifacts": required_missing,
        "parse_failures": parse_failure_names,
        "consumer_without_source": consumer_without_source,
        "record_count_mismatches": record_count_mismatches,
        "unmapped_fields": unmapped_fields,
        "artifact_matrix": artifact_rows,
        "artifacts": artifacts,
    }


def build_sqlite_session_coverage_audit(
    session_root: str | Path, *, player_log_paths: Iterable[str | Path] = (),
    verify_integrity: bool = True, progress_callback=None,
) -> dict[str, Any]:
    """Profile canonical Viewer SQLite evidence without reading JSONL sidecars.

    ``verify_integrity`` may be disabled only when the caller has already run
    the full SQLite integrity check against this exact unchanged file.
    """
    from collections import defaultdict
    try:
        from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader
    except ImportError:
        from sqlite_audit_reader import ViewerSQLiteAuditReader

    root = Path(session_root)
    database = root / "viewer_session.sqlite3"
    if not database.is_file():
        raise FileNotFoundError(f"SQLite canônico da sessão ausente: {database}")

    log_numbers = set()
    for value in player_log_paths:
        match = re.fullmatch(r"player_(\d+)_log\.tft", Path(value).name, re.IGNORECASE)
        if match:
            log_numbers.add(int(match.group(1)))

    field_profiles = defaultdict(lambda: defaultdict(lambda: {
        "count": 0, "null_count": 0, "types": Counter(),
    }))
    player_intervals = defaultdict(lambda: {
        "event_count": 0, "min_sequence": None, "max_sequence": None,
        "min_step": None, "max_step": None, "min_round": None, "max_round": None,
    })
    with ViewerSQLiteAuditReader(
        database, verify_integrity=verify_integrity
    ) as reader:
        # Every table is streamed immediately below and its exact count is
        # accumulated there. Running COUNT(*) first performed six redundant
        # scans (including over the large player_events table).
        table_counts: dict[str, int] = {}
        sqlite_player_ids = set(reader.player_ids())
        metadata = dict(reader.session_metadata)
        iterators = {
            "player_events": (
                record for player_id in sorted(sqlite_player_ids)
                for record in reader.iter_player_events(player_id)
            ),
            "session_events": reader.iter_session_events(),
            "decision_context": reader.iter_decision_context(),
            "composition_diagnostics": reader.iter_composition_diagnostics(),
            "strategic_direction_pivots": reader.iter_strategic_pivots(),
            "persistence_errors": reader.iter_persistence_errors(),
        }
        total_records = 0
        for table_name, records in iterators.items():
            count = 0
            for record in records:
                count += 1
                total_records += 1
                for path, value_type, is_null in _walk_fields(record):
                    profile = field_profiles[table_name][path]
                    profile["count"] += 1
                    profile["null_count"] += int(is_null)
                    profile["types"][value_type] += 1
                if table_name == "player_events":
                    player_number = record.get("player_number")
                    if type(player_number) is not int:
                        player_id = record.get("player_id")
                        player_number = player_id + 1 if type(player_id) is int else None
                    if type(player_number) is int:
                        interval = player_intervals[player_number]
                        interval["event_count"] += 1
                        for source_key, minimum_key, maximum_key in (
                            ("sequence_id", "min_sequence", "max_sequence"),
                            ("step", "min_step", "max_step"),
                            ("round", "min_round", "max_round"),
                        ):
                            value = record.get(source_key)
                            if type(value) is int:
                                interval[minimum_key] = value if interval[minimum_key] is None else min(interval[minimum_key], value)
                                interval[maximum_key] = value if interval[maximum_key] is None else max(interval[maximum_key], value)
                if callable(progress_callback) and total_records % 256 == 0:
                    progress_callback(total_records)
            table_counts[table_name] = count

    expected_players = set(range(1, 9))
    missing_text_logs = sorted(expected_players - log_numbers)
    extra_text_logs = sorted(log_numbers - expected_players)
    sqlite_player_numbers = {player_id + 1 for player_id in sqlite_player_ids}
    missing_sqlite_players = sorted(expected_players - sqlite_player_numbers)
    extra_sqlite_players = sorted(sqlite_player_numbers - expected_players)
    table_reports = {}
    for table_name, fields in sorted(field_profiles.items()):
        table_reports[table_name] = {
            "record_count": table_counts.get(table_name, 0),
            "field_count": len(fields),
            "fields": {
                path: {
                    "count": profile["count"],
                    "null_count": profile["null_count"],
                    "types": dict(sorted(profile["types"].items())),
                }
                for path, profile in sorted(fields.items())
            },
        }
    complete = not (missing_text_logs or extra_text_logs or missing_sqlite_players or extra_sqlite_players)
    return {
        "schema_version": 2,
        "status": "complete" if complete else "incomplete",
        "complete": complete,
        "source": "viewer_session.sqlite3",
        "session_metadata": {
            key: metadata.get(key) for key in (
                "match_id", "schema_version", "termination_status", "termination_reason",
                "created_at", "seed", "engine",
            ) if metadata.get(key) is not None
        },
        "summary": {
            "expected_player_count": 8,
            "text_log_player_count": len(log_numbers),
            "sqlite_player_count": len(sqlite_player_numbers),
            "player_event_count": table_counts.get("player_events", 0),
            "table_count": len(table_counts),
            "record_count": total_records,
            "field_path_count": sum(len(value) for value in field_profiles.values()),
            "missing_text_log_players": len(missing_text_logs),
            "extra_text_log_players": len(extra_text_logs),
            "missing_sqlite_players": len(missing_sqlite_players),
            "extra_sqlite_players": len(extra_sqlite_players),
            "player_event_count": table_counts.get("player_events", 0),
        },
        "players": {
            "expected": sorted(expected_players),
            "text_logs_present": sorted(log_numbers),
            "sqlite_events_present": sorted(sqlite_player_numbers),
            "missing_text_logs": missing_text_logs,
            "extra_text_logs": extra_text_logs,
            "missing_sqlite_players": missing_sqlite_players,
            "extra_sqlite_players": extra_sqlite_players,
            "event_intervals": {str(player): values for player, values in sorted(player_intervals.items())},
        },
        "tables": {
            name: {"record_count": count, **table_reports.get(name, {"field_count": 0, "fields": {}})}
            for name, count in sorted(table_counts.items())
        },
        "field_level_analysis_proven": False,
        "interpretation": (
            "A presença e o perfil dos campos são comprovados pela leitura do SQLite. "
            "O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado."
        ),
    }


def format_sqlite_session_coverage_markdown(audit: dict[str, Any]) -> str:
    summary = audit["summary"]
    players = audit["players"]
    lines = [
        "# Cobertura da evidência SQLite da sessão",
        "",
        f"- Estado da cobertura: **{audit['status']}**.",
        f"- Match ID: {audit.get('session_metadata', {}).get('match_id', 'indisponível')}.",
        f"- Jogadores esperados: {summary['expected_player_count']}.",
        f"- Arquivos .tft encontrados: {summary['text_log_player_count']}.",
        f"- Jogadores com eventos SQLite: {summary['sqlite_player_count']}.",
        f"- Registros estruturados perfilados: {summary['record_count']}.",
        f"- Caminhos de campos observados: {summary['field_path_count']}.",
        "",
        "## Cobertura por jogador",
        "",
        "| Jogador | .tft | Eventos SQLite | Estado |",
        "|---:|---|---|---|",
    ]
    text_players = set(players["text_logs_present"])
    sqlite_players = set(players["sqlite_events_present"])
    for player in players["expected"]:
        has_text = player in text_players
        has_sqlite = player in sqlite_players
        interval = players.get("event_intervals", {}).get(str(player), {})
        sequence_range = (
            f"{interval.get('min_sequence')}–{interval.get('max_sequence')}"
            if interval.get("min_sequence") is not None else "—"
        )
        round_range = (
            f"{interval.get('min_round')}–{interval.get('max_round')}"
            if interval.get("min_round") is not None else "—"
        )
        status = "completo" if has_text and has_sqlite else "lacuna"
        lines.append(
            f"| {player} | {'sim' if has_text else 'não'} | "
            f"{interval.get('event_count', 0)} | {sequence_range} | {round_range} | {status} |"
        )
    for key, label in (
        ("missing_text_logs", "Logs .tft ausentes"),
        ("missing_sqlite_players", "Jogadores sem eventos SQLite"),
        ("extra_text_logs", "Logs .tft fora do intervalo esperado"),
        ("extra_sqlite_players", "IDs SQLite fora do intervalo esperado"),
    ):
        values = players[key]
        lines.append(f"- {label}: {', '.join(map(str, values)) if values else 'nenhum'}.")
    lines.extend([
        "",
        "## Cobertura por tabela e campos observados",
        "",
        "| Tabela | Registros | Caminhos de campo |",
        "|---|---:|---:|",
    ])
    for name, table in audit["tables"].items():
        lines.append(f"| {name} | {table['record_count']} | {table['field_count']} |")
    for name, table in audit["tables"].items():
        if not table["fields"]:
            continue
        lines.extend(["", f"### {name}", "", "| Campo | Ocorrências | Nulos | Tipos |", "|---|---:|---:|---|"])
        for field, profile in table["fields"].items():
            types = ", ".join(f"{kind}: {count}" for kind, count in profile["types"].items())
            lines.append(f"| {field} | {profile['count']} | {profile['null_count']} | {types} |")
    lines.extend([
        "",
        "## Limites de interpretação",
        "",
        audit["interpretation"],
        "A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.",
        "A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.",
        "",
    ])
    return "\n".join(lines)


def format_artifact_coverage_markdown(audit: dict[str, Any]) -> str:
    summary = audit["summary"]
    lines = [
        "# Cobertura dos artefatos e campos da sessão",
        "",
        f"**Status: {audit['status'].upper()}**",
        "",
        audit["completion_rule"],
        "",
        "## Resumo",
        "",
        f"- Arquivos físicos encontrados (sem partes): {summary['physical_file_count']}.",
        f"- Arquivos de parte encontrados: {summary['physical_part_file_count']}.",
        f"- Partes órfãs não referenciadas: {summary['orphaned_part_file_count']}.",
        f"- Artefatos declarados no manifesto: {summary['declared_artifact_count']}.",
        f"- Artefatos JSON/JSONL perfilados: {summary['logical_json_artifact_count']}.",
        f"- Campos observados: {summary['observed_field_count']}.",
        f"- Campos sem destino candidato: {summary['unmapped_field_count']}.",
        f"- Arquivos presentes e não indexados: {summary['undeclared_file_count']}.",
        f"- Artefatos declarados ausentes: {summary['missing_declared_count']}.",
        f"- Artefatos obrigatórios ausentes: {summary['required_missing_count']}.",
        f"- Arquivos com falha de parse: {summary['parse_failure_count']}.",
        f"- Consumidores mapeados sem fonte: {summary['consumer_without_source_count']}.",
        f"- Divergências de contagem vs manifesto: {summary['record_count_mismatch_count']}.",
        f"- Campos com referência estática no código: {summary['static_field_reference_count']}.",
        "",
        "## Matriz de artefatos",
        "",
        "| Artefato | Presente | Indexado | Leitor mapeado | Destino do relatório | Status |",
        "|---|---:|---:|---|---|---|",
    ]
    for row in audit["artifact_matrix"]:
        reports = ", ".join(row["candidate_reports"]) or "não mapeado"
        lines.append(
            f"| {row['name']} | {'sim' if row['produced_or_present'] else 'não'} "
            f"| {'sim' if row['declared'] else 'não'} | {row['reader'] or 'não'} "
            f"| {reports} | {row['status']} |"
        )
    lines.extend(["", "## Partes órfãs", ""])
    if audit["orphaned_part_files"]:
        lines.extend(f"- `{name}`" for name in audit["orphaned_part_files"])
    else:
        lines.append("Nenhuma parte física órfã encontrada.")
    lines.extend(["", "## Consumidores sem fonte", ""])
    if audit["consumer_without_source"]:
        lines.extend(f"- `{name}`" for name in audit["consumer_without_source"])
    else:
        lines.append("Nenhum consumidor mapeado sem fonte.")
    lines.extend(["", "## Campos sem destino candidato", ""])
    if audit["unmapped_fields"]:
        lines.extend(
            f"- `{item['artifact']}{item['field'][1:] if item['field'].startswith('$') else item['field']}`"
            for item in audit["unmapped_fields"][:500]
        )
        if len(audit["unmapped_fields"]) > 500:
            lines.append(f"- ... mais {len(audit['unmapped_fields']) - 500} campos.")
    else:
        lines.append("Nenhum campo sem destino candidato.")
    lines.extend([
        "",
        "## Limite da evidência",
        "",
        "Este relatório prova descoberta e parse dos campos e registra destinos candidatos. "
        "Ele **não** afirma que cada campo foi semanticamente usado por uma regra ou métrica. "
        "A comprovação campo-a-campo exige instrumentação nos consumidores; por isso, "
        "`field_level_analysis_proven` permanece falso até essa instrumentação existir.",
        "",
    ])
    return "\n".join(lines)
