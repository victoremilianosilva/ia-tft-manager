"""Validate session-linked native training artifacts without loading checkpoints."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from viewer.audit_path_redaction import redact_local_paths


_METADATA_KEYS = {
    "created_at", "initial_policy_state_sha256", "identity_sha256",
    "manifest_sha256", "checkpoint_migration",
}


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _canonical_hash(value: Any) -> str:
    encoded = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"manifest is not an object: {path.name}")
    return value


def _safe_child(root: Path, relative: Any) -> Path:
    if not isinstance(relative, str) or not relative.strip():
        raise ValueError("manifest file reference is empty")
    candidate = (root / relative).resolve()
    candidate.relative_to(root.resolve())
    return candidate


def _validate_run_manifest(path: Path) -> list[str]:
    errors = []
    manifest = _load_json(path)
    identity = {
        key: value for key, value in manifest.items()
        if key not in _METADATA_KEYS
    }
    if manifest.get("identity_sha256") != _canonical_hash(identity):
        errors.append("training run identity_sha256 mismatch")
    full_payload = {
        key: value for key, value in manifest.items() if key != "manifest_sha256"
    }
    if manifest.get("manifest_sha256") != _canonical_hash(full_payload):
        errors.append("training run manifest_sha256 mismatch")
    return errors


def audit_training_provenance(
    session_metadata: dict[str, Any] | None,
    *,
    repository_root: str | Path,
    session_root: str | Path,
    verify_checkpoint_hash: bool = False,
) -> dict[str, Any]:
    """Check the checkpoint/run-manifest chain explicitly linked by session metadata."""
    metadata = session_metadata if isinstance(session_metadata, dict) else {}
    root = Path(repository_root).resolve()
    session = Path(session_root).resolve()
    raw_checkpoint = metadata.get("checkpoint_path")
    expected_checkpoint_sha = metadata.get("checkpoint_sha256")
    result: dict[str, Any] = {
        "schema_version": 1,
        "status": "not_linked",
        "checkpoint_path": str(raw_checkpoint) if raw_checkpoint else None,
        "session_checkpoint_sha256": expected_checkpoint_sha,
        "artifact_manifest": None,
        "run_manifest": None,
        "source_identity": None,
        "checkpoint_hash_verified": False,
        "errors": [],
        "warnings": [],
    }
    if not raw_checkpoint:
        result["warnings"].append(
            "A sessão não publicou checkpoint_path; não há referência explícita para seguir."
        )
        return result

    checkpoint_candidate = Path(str(raw_checkpoint)).expanduser()
    if not checkpoint_candidate.is_absolute():
        candidates = (session / checkpoint_candidate, root / checkpoint_candidate)
        checkpoint_candidate = next(
            (item.resolve() for item in candidates if item.exists()),
            candidates[0].resolve(),
        )
    else:
        checkpoint_candidate = checkpoint_candidate.resolve()
    result["checkpoint_path"] = str(checkpoint_candidate)
    if not checkpoint_candidate.is_file():
        result["status"] = "invalid"
        result["errors"].append("checkpoint_path aponta para arquivo inexistente")
        return result

    artifact_manifest_path = None
    search_directories = [checkpoint_candidate.parent]
    if checkpoint_candidate.parent == root or root in checkpoint_candidate.parent.parents:
        search_directories.extend(
            parent for parent in checkpoint_candidate.parent.parents
            if parent != checkpoint_candidate.parent
            and (parent == root or root in parent.parents)
        )
    for directory in search_directories:
        candidate = directory / "artifact_manifest.json"
        if candidate.is_file():
            artifact_manifest_path = candidate
            break

    # Training backups live under training_runs/<run-id>/, while Viewer metadata
    # points at the global checkpoint. Match the published backup by its declared
    # checkpoint digest (and, when available, its global-checkpoint reference).
    if artifact_manifest_path is None:
        training_runs_root = root / "training_runs"
        matching_manifests = []
        if training_runs_root.is_dir():
            for candidate in training_runs_root.glob("*/artifact_manifest.json"):
                try:
                    candidate_manifest = _load_json(candidate)
                except (OSError, UnicodeError, ValueError, json.JSONDecodeError):
                    continue
                declared_sha = candidate_manifest.get("checkpoint_sha256")
                global_reference_matches = False
                global_reference = candidate_manifest.get("global_checkpoint")
                if global_reference:
                    try:
                        global_reference_matches = (
                            _safe_child(root, global_reference).resolve()
                            == checkpoint_candidate.resolve()
                        )
                    except (ValueError, OSError):
                        global_reference_matches = False
                if (
                    expected_checkpoint_sha and declared_sha == expected_checkpoint_sha
                ) or (not expected_checkpoint_sha and global_reference_matches):
                    matching_manifests.append(candidate)
        if len(matching_manifests) == 1:
            artifact_manifest_path = matching_manifests[0]
        elif len(matching_manifests) > 1:
            result["status"] = "ambiguous_artifact_manifest"
            result["warnings"].append(
                "Mais de um artifact_manifest corresponde ao checkpoint da sessão; nenhum foi escolhido arbitrariamente."
            )
            result["candidate_artifact_manifests"] = [
                str(item) for item in matching_manifests
            ]
            return result

    if artifact_manifest_path is None:
        result["status"] = "checkpoint_present_manifest_not_found"
        result["warnings"].append(
            "Checkpoint existe, mas nenhum artifact_manifest.json foi encontrado em seus diretórios ancestrais."
        )
        if expected_checkpoint_sha and verify_checkpoint_hash:
            actual = _sha256_file(checkpoint_candidate)
            result["checkpoint_hash_verified"] = actual == expected_checkpoint_sha
            if actual != expected_checkpoint_sha:
                result["status"] = "invalid"
                result["errors"].append("checkpoint SHA-256 diverge dos metadados da sessão")
        return result

    result["artifact_manifest"] = str(artifact_manifest_path)
    try:
        artifact = _load_json(artifact_manifest_path)
        artifact_root = artifact_manifest_path.parent
        if artifact.get("artifact_id") != "tft.ppo.native-training-backup":
            result["errors"].append("artifact_manifest artifact_id incompatível")
        if artifact.get("artifact_version") != 1:
            result["errors"].append("artifact_manifest artifact_version incompatível")
        checkpoint_file = _safe_child(artifact_root, artifact.get("checkpoint_file"))
        if not checkpoint_file.is_file():
            raise FileNotFoundError("artifact_manifest checkpoint_file não existe")
        artifact_checkpoint_sha = artifact.get("checkpoint_sha256")
        if expected_checkpoint_sha and artifact_checkpoint_sha != expected_checkpoint_sha:
            result["errors"].append(
                "checkpoint_sha256 do artifact_manifest diverge do checkpoint registrado pela sessão"
            )
        if checkpoint_candidate.resolve() != checkpoint_file.resolve():
            if not expected_checkpoint_sha or artifact_checkpoint_sha != expected_checkpoint_sha:
                result["errors"].append(
                    "checkpoint_path da sessão não corresponde ao arquivo publicado no artifact_manifest"
                )

        run_manifest_file = _safe_child(artifact_root, artifact.get("run_manifest_file"))
        if not run_manifest_file.is_file():
            raise FileNotFoundError("artifact_manifest run_manifest_file não existe")
        result["run_manifest"] = str(run_manifest_file)
        run_manifest_document = _load_json(run_manifest_file)
        source = run_manifest_document.get("source")
        if isinstance(source, dict):
            source_fields = {key: source.get(key) for key in (
                "revision", "tree_oid", "working_tree_dirty", "tracked_diff_sha256"
            )}
            source_errors = []
            for field in ("revision", "tree_oid"):
                value = source_fields[field]
                if value is not None and (
                    not isinstance(value, str) or len(value) != 40
                    or any(char not in "0123456789abcdef" for char in value.casefold())
                ):
                    source_errors.append(f"source.{field} inválido")
            diff_hash = source_fields["tracked_diff_sha256"]
            if diff_hash is not None and (
                not isinstance(diff_hash, str) or len(diff_hash) != 64
                or any(char not in "0123456789abcdef" for char in diff_hash.casefold())
            ):
                source_errors.append("source.tracked_diff_sha256 inválido")
            if source_fields["working_tree_dirty"] is not None and not isinstance(source_fields["working_tree_dirty"], bool):
                source_errors.append("source.working_tree_dirty inválido")
            source_fields["status"] = (
                "invalid" if source_errors else
                "complete" if all(source_fields[key] is not None for key in (
                    "revision", "tree_oid", "working_tree_dirty", "tracked_diff_sha256"
                )) else "partial"
            )
            source_fields["errors"] = source_errors
            result["source_identity"] = source_fields
            result["errors"].extend(source_errors)
        else:
            result["source_identity"] = {"status": "not_recorded"}
            result["warnings"].append(
                "O run manifest não contém source identity; commit, dirty tree e diff hash de origem não podem ser verificados."
            )
        expected_run_sha = artifact.get("run_manifest_sha256")
        actual_run_sha = _sha256_file(run_manifest_file)
        if expected_run_sha != actual_run_sha:
            result["errors"].append("run_manifest_sha256 diverge do arquivo publicado")
        result["errors"].extend(_validate_run_manifest(run_manifest_file))

        global_checkpoint = artifact.get("global_checkpoint")
        global_path = None
        if not global_checkpoint:
            result["errors"].append("artifact_manifest global_checkpoint ausente")
        if global_checkpoint:
            for reference_root in (root, artifact_root):
                try:
                    candidate = _safe_child(reference_root, global_checkpoint)
                except (ValueError, OSError):
                    continue
                if candidate.is_file():
                    global_path = candidate
                    break
            if global_path is None:
                result["errors"].append("global_checkpoint aponta para arquivo inexistente")
            elif (
                global_path.resolve() != checkpoint_candidate.resolve()
                and (
                    not expected_checkpoint_sha
                    or artifact_checkpoint_sha != expected_checkpoint_sha
                )
            ):
                result["errors"].append(
                    "global_checkpoint do artifact_manifest não corresponde ao checkpoint registrado pela sessão"
                )

        if verify_checkpoint_hash:
            paths_to_verify = {
                str(item.resolve()): item
                for item in (checkpoint_candidate, checkpoint_file, global_path)
                if item is not None
            }
            verified_hashes = {}
            for label_path, path_to_verify in paths_to_verify.items():
                actual_sha = _sha256_file(path_to_verify)
                verified_hashes[label_path] = actual_sha == artifact_checkpoint_sha
                if expected_checkpoint_sha and actual_sha != expected_checkpoint_sha:
                    result["errors"].append(
                        f"checkpoint SHA-256 diverge dos metadados da sessão: {path_to_verify.name}"
                    )
                if actual_sha != artifact_checkpoint_sha:
                    result["errors"].append(
                        f"checkpoint SHA-256 diverge do artifact_manifest: {path_to_verify.name}"
                    )
            result["checkpoint_hash_verified"] = bool(verified_hashes) and all(verified_hashes.values())
            result["checkpoint_hashes_verified"] = verified_hashes
        else:
            result["warnings"].append(
                "O hash binário do checkpoint não foi recalculado para evitar uma leitura integral adicional; "
                "a associação foi conferida pelos hashes declarados nos manifests."
            )
    except (OSError, UnicodeError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        result["errors"].append(f"{type(exc).__name__}: {exc}")

    if not expected_checkpoint_sha:
        result["warnings"].append(
            "A sessão não registrou checkpoint_sha256; a ligação binária entre a sessão e o artifact manifest não pode ser confirmada."
        )
    if result["errors"]:
        result["status"] = "invalid"
    elif not expected_checkpoint_sha:
        result["status"] = "partial"
    else:
        result["status"] = "manifest_chain_consistent"
    return result


def format_training_provenance(audit: dict[str, Any]) -> str:
    lines = [
        "# Proveniência do treinamento e checkpoint",
        "",
        f"- Estado: `{audit.get('status', 'unknown')}`.",
        f"- Checkpoint da sessão: {audit.get('checkpoint_path') or 'não informado'}.",
        f"- SHA-256 declarado pela sessão: {audit.get('session_checkpoint_sha256') or 'indisponível'}.",
        f"- Artifact manifest: {audit.get('artifact_manifest') or 'não encontrado'}.",
        f"- Run manifest: {audit.get('run_manifest') or 'não encontrado'}.",
        f"- Hash binário do checkpoint recalculado: {'sim' if audit.get('checkpoint_hash_verified') else 'não'}.",
        "",
        "## Erros",
        "",
    ]
    lines.extend(f"- {item}" for item in audit.get("errors", []) or ["Nenhum erro detectado na cadeia disponível."])
    source = audit.get("source_identity") or {}
    lines.extend([
        "",
        "## Identidade Git da origem do treinamento",
        "",
        f"- Estado: {source.get('status', 'not_recorded')}.",
        f"- Commit/revision: {source.get('revision') or 'indisponível'}.",
        f"- Tree OID: {source.get('tree_oid') or 'indisponível'}.",
        f"- Working tree dirty: {source.get('working_tree_dirty') if source.get('working_tree_dirty') is not None else 'indisponível'}.",
        f"- SHA-256 do diff rastreado: {source.get('tracked_diff_sha256') or 'indisponível'}.",
        "",
        "Dirty flag e diff hash descrevem o checkout no momento do treinamento, conforme o run manifest; não são inferidos do checkout usado para gerar esta auditoria.",
    ])
    lines.extend(f"- {item}" for item in source.get("errors", []))
    lines.extend(["", "## Limitações e avisos", ""])
    lines.extend(f"- {item}" for item in audit.get("warnings", []) or ["Nenhuma limitação adicional registrada."])
    lines.extend([
        "",
        "A ausência de referência explícita não é convertida em sucesso: o estado permanece not_linked ou checkpoint_present_manifest_not_found. O checkpoint não é carregado nem desserializado por esta auditoria.",
    ])
    return redact_local_paths("\n".join(lines) + "\n")
