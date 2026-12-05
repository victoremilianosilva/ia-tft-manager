"""Publish completed Viewer sessions to a private GitHub repository.

Runtime entrypoint: the desktop Viewer only. The module uses the Python standard
library and GitHub's Git Database API; training code never imports it.
"""
from __future__ import annotations

import base64
import codecs
import hashlib
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Mapping

from viewer.partitioned_artifacts import validate_session_artifact_manifest

PUBLICATION_FORMAT = "tft_viewer_audit_repository_v2"
DEFAULT_AUDIT_REPOSITORY = "victoremilianosilva/ia-tft-logs"
PUBLICATION_SCHEMA_VERSION = 2
MAX_PART_SOURCE_BYTES = 1024 * 1024
MATCH_ID_PATTERN = re.compile(r"^[A-Za-z0-9._-]{1,128}$")
SHA256_PATTERN = re.compile(r"^[a-f0-9]{64}$")
GIT_OBJECT_SHA_PATTERN = re.compile(r"^[a-f0-9]{40}$")
REPOSITORY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


@dataclass(frozen=True)
class PublicationConfig:
    repository: str
    token: str
    branch: str

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> "PublicationConfig":
        env = os.environ if environ is None else environ
        repository = env.get("TFT_VIEWER_AUDIT_GITHUB_REPOSITORY", DEFAULT_AUDIT_REPOSITORY).strip()
        token = env.get("TFT_VIEWER_AUDIT_GITHUB_TOKEN", "").strip()
        branch = env.get("TFT_VIEWER_AUDIT_GITHUB_BRANCH", "main").strip() or "main"
        if not REPOSITORY_PATTERN.fullmatch(repository):
            raise ValueError(
                "TFT_VIEWER_AUDIT_GITHUB_REPOSITORY deve apontar para um repositório privado owner/name."
            )
        if not token:
            raise ValueError("TFT_VIEWER_AUDIT_GITHUB_TOKEN não foi configurado no Viewer.")
        if (
            branch.startswith("/")
            or branch.endswith("/")
            or ".." in branch
            or any(not (char.isalnum() or char in "-_./") for char in branch)
        ):
            raise ValueError("TFT_VIEWER_AUDIT_GITHUB_BRANCH inválida.")
        return cls(repository=repository, token=token, branch=branch)


def _safe_repository_path(name: str) -> str:
    if not isinstance(name, str) or not name or "\\" in name:
        raise ValueError("Nome de arquivo inválido na sessão Viewer.")
    path = PurePosixPath(name)
    if (
        path.is_absolute()
        or path.as_posix() != name
        or any(part in {"", ".", ".."} for part in path.parts)
        or (path.parts and ":" in path.parts[0])
    ):
        raise ValueError("Caminho inseguro na sessão Viewer.")
    return path.as_posix()


def _detect_source_revision() -> str:
    repository_root = Path(__file__).resolve().parents[1]
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repository_root,
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return "unknown"
    revision = result.stdout.strip()
    return revision if re.fullmatch(r"[a-f0-9]{40,64}", revision) else "unknown"


def _sha256_and_size(path: Path) -> tuple[str, int]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


def _is_utf8(path: Path) -> bool:
    decoder = codecs.getincrementaldecoder("utf-8")("strict")
    try:
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                decoder.decode(chunk)
            decoder.decode(b"", final=True)
    except UnicodeDecodeError:
        return False
    return True


def _iter_source_parts(path: Path, encoding: str):
    """Yield (original bytes, GitHub-readable UTF-8 text bytes)."""
    # Keep every file up to the threshold in one Git blob. Larger files are
    # streamed in bounded chunks below.
    if path.stat().st_size <= MAX_PART_SOURCE_BYTES:
        raw = path.read_bytes()
        yield raw, base64.b64encode(raw) if encoding == "base64" else raw
        return

    if encoding == "base64":
        chunk_size = MAX_PART_SOURCE_BYTES - (MAX_PART_SOURCE_BYTES % 3)
        with path.open("rb") as stream:
            emitted = False
            while True:
                raw = stream.read(chunk_size)
                if not raw:
                    if not emitted:
                        yield b"", b""
                    break
                emitted = True
                yield raw, base64.b64encode(raw)
        return

    decoder = codecs.getincrementaldecoder("utf-8")("strict")
    pending = b""
    emitted = False
    with path.open("rb") as stream:
        while True:
            # Reserve up to three bytes for a UTF-8 code point carried from the
            # previous block so every emitted part stays within the byte limit.
            block = stream.read(MAX_PART_SOURCE_BYTES - 4)
            eof = not block
            data = pending + block
            if not data:
                if not emitted:
                    yield b"", b""
                break
            if eof:
                decoder.decode(b"", final=True)
                yield data, data
                break
            decoder.decode(block, final=False)
            pending_bytes, _ = decoder.getstate()
            cut = len(data) - len(pending_bytes)
            if cut:
                emitted = True
                yield data[:cut], data[:cut]
            pending = data[cut:]


def _github_request(
    config: PublicationConfig,
    method: str,
    api_path: str,
    payload: Mapping[str, Any] | None = None,
    *,
    request_timeout: int = 120,
) -> dict[str, Any]:
    body = None if payload is None else json.dumps(
        payload, ensure_ascii=False, separators=(",", ":")
    ).encode("utf-8")
    request = urllib.request.Request(
        f"https://api.github.com{api_path}",
        data=body,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {config.token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/vnd.github+json",
            "User-Agent": "TFT-Viewer-Audit-Publisher",
        },
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=request_timeout) as response:
                raw = response.read()
                return json.loads(raw.decode("utf-8")) if raw else {}
        except urllib.error.HTTPError as exc:
            if exc.code in {500, 502, 503, 504} and attempt < 2:
                time.sleep(2 ** attempt)
                continue
            try:
                error_payload = json.loads(exc.read().decode("utf-8"))
                detail = str(error_payload.get("message", ""))
            except (UnicodeDecodeError, json.JSONDecodeError):
                detail = ""
            if exc.code == 404:
                detail = detail or "recurso não encontrado; confirme repositório e branch."
            elif exc.code in {401, 403}:
                detail = detail or "token sem autenticação/permissão Contents: write."
            elif exc.code == 409:
                detail = detail or "a branch mudou durante a publicação."
            raise RuntimeError(f"GitHub API retornou HTTP {exc.code}: {detail or 'falha na operação'}.") from None
        except urllib.error.URLError as exc:
            if attempt < 2:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"Não foi possível alcançar o GitHub: {exc.reason}") from None
    raise RuntimeError("Falha inesperada na comunicação com o GitHub.")


def _upload_blob(
    request_fn: Callable[[str, str, Mapping[str, Any] | None], dict[str, Any]],
    repository_path: str,
    content: bytes,
) -> str:
    result = request_fn(
        "POST",
        f"{repository_path}/git/blobs",
        {"content": base64.b64encode(content).decode("ascii"), "encoding": "base64"},
    )
    sha = str(result.get("sha", ""))
    if not GIT_OBJECT_SHA_PATTERN.fullmatch(sha):
        raise RuntimeError("GitHub não retornou um SHA válido para o arquivo de auditoria.")
    return sha


def _read_session_files(root: Path) -> list[tuple[str, Path, str, str, int]]:
    manifest_path = root / "viewer_artifacts.manifest.json"
    if not root.is_dir() or not manifest_path.is_file():
        raise FileNotFoundError("Sessão Viewer sem viewer_artifacts.manifest.json.")
    validate_session_artifact_manifest(manifest_path)

    files = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Link simbólico não pode ser publicado: {path.relative_to(root)}")
        if not path.is_file():
            continue
        relative = _safe_repository_path(path.relative_to(root).as_posix())
        if relative in {"latest.json", "publication_manifest.json"}:
            raise ValueError(f"A sessão usa um nome reservado: {relative}")
        if path.name.endswith((".tmp", ".temp")):
            raise ValueError(f"Arquivo temporário impede publicação íntegra: {relative}")
        digest, size = _sha256_and_size(path)
        encoding = "utf-8" if _is_utf8(path) else "base64"
        files.append((relative, path, digest, encoding, size))

    if "viewer_artifacts.manifest.json" not in {item[0] for item in files}:
        raise ValueError("Manifesto raiz não está incluído na sessão.")
    return files




def _validate_complete_audit_bundle(root: Path) -> dict[str, Any]:
    """Require every generated audit deliverable to exist and match its bundle hash."""
    audit_dir = root / "audit"
    manifest_path = audit_dir / "audit_bundle_manifest.json"
    if audit_dir.is_symlink() or not manifest_path.is_file() or manifest_path.is_symlink():
        raise ValueError(
            "Pacote completo da auditoria ausente; gere a auditoria antes de publicar."
        )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (
        manifest.get("format") != "tft_viewer_complete_audit_bundle"
        or manifest.get("schema_version") != 1
    ):
        raise ValueError("Manifesto do pacote completo da auditoria incompatível.")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("Manifesto do pacote de auditoria não contém arquivos.")
    required = {
        "audit_report.json",
        "artifact_coverage.json",
        "behavioral_report.json",
        "audit_qualidade_partida.md",
        "audit_qualidade_partida.html",
    }
    seen = set()
    total_bytes = 0
    for entry in files:
        if not isinstance(entry, dict):
            raise ValueError("Entrada inválida no manifesto do pacote de auditoria.")
        relative = _safe_repository_path(str(entry.get("path", "")))
        if relative in seen:
            raise ValueError(f"Arquivo duplicado no pacote de auditoria: {relative}")
        seen.add(relative)
        candidate = audit_dir / relative
        if candidate.is_symlink() or not candidate.is_file():
            raise FileNotFoundError(f"Entregável da auditoria ausente: audit/{relative}")
        resolved = candidate.resolve()
        if audit_dir.resolve() not in resolved.parents:
            raise ValueError(f"Arquivo fora da pasta de auditoria: {relative}")
        size = int(entry.get("size_bytes", -1))
        digest = str(entry.get("sha256", ""))
        actual_digest, actual_size = _sha256_and_size(candidate)
        if size != actual_size or digest != actual_digest:
            raise ValueError(f"Integridade divergente no relatório da auditoria: {relative}")
        total_bytes += actual_size
    missing = sorted(required - seen)
    if missing:
        raise ValueError(
            "Pacote de auditoria incompleto; faltam: " + ", ".join(missing)
        )
    if int(manifest.get("file_count", -1)) != len(files):
        raise ValueError("Contagem de arquivos divergente no pacote de auditoria.")
    if int(manifest.get("total_bytes", -1)) != total_bytes:
        raise ValueError("Tamanho total divergente no pacote de auditoria.")
    return manifest


def _commit_snapshot(
    config: PublicationConfig,
    request_fn: Callable[[str, str, Mapping[str, Any] | None], dict[str, Any]],
    entries: list[dict[str, str]],
    match_id: str,
    snapshot_id: str,
) -> str:
    owner, repository = config.repository.split("/", 1)
    repository_path = f"/repos/{owner}/{repository}"
    encoded_branch = urllib.parse.quote(config.branch, safe="/")

    for attempt in range(3):
        reference = request_fn("GET", f"{repository_path}/git/ref/heads/{encoded_branch}", None)
        parent_sha = str(reference.get("object", {}).get("sha", ""))
        if not parent_sha:
            raise RuntimeError("GitHub não retornou o commit atual da branch de auditoria.")
        parent = request_fn("GET", f"{repository_path}/git/commits/{parent_sha}", None)
        base_tree = str(parent.get("tree", {}).get("sha", ""))
        if not base_tree:
            raise RuntimeError("GitHub não retornou a árvore atual da branch de auditoria.")

        tree = request_fn(
            "POST",
            f"{repository_path}/git/trees",
            {"base_tree": base_tree, "tree": entries},
        )
        tree_sha = str(tree.get("sha", ""))
        if not tree_sha:
            raise RuntimeError("GitHub não conseguiu montar a árvore da auditoria.")
        commit = request_fn(
            "POST",
            f"{repository_path}/git/commits",
            {
                "message": f"Publish Viewer audit {match_id} ({snapshot_id[:12]})",
                "tree": tree_sha,
                "parents": [parent_sha],
            },
        )
        commit_sha = str(commit.get("sha", ""))
        if not commit_sha:
            raise RuntimeError("GitHub não retornou o commit da auditoria.")
        try:
            reference_path = f"{repository_path}/git/ref/heads/{encoded_branch}"
            request_fn(
                "PATCH",
                f"{repository_path}/git/refs/heads/{encoded_branch}",
                {"sha": commit_sha, "force": False},
            )

            # Read-after-write verification: the branch must point at the new
            # commit and its persisted tree must contain every uploaded blob.
            verified_reference = request_fn("GET", reference_path, None)
            verified_head = str(verified_reference.get("object", {}).get("sha", ""))
            if verified_head != commit_sha:
                raise RuntimeError(
                    "GitHub não confirmou a atualização da branch para o commit publicado."
                )
            verified_commit = request_fn(
                "GET", f"{repository_path}/git/commits/{commit_sha}", None
            )
            verified_tree_sha = str(verified_commit.get("tree", {}).get("sha", ""))
            if not verified_tree_sha:
                raise RuntimeError("GitHub não confirmou a árvore do commit publicado.")
            verified_tree = request_fn(
                "GET",
                f"{repository_path}/git/trees/{verified_tree_sha}?recursive=1",
                None,
            )
            if verified_tree.get("truncated") is True:
                raise RuntimeError(
                    "GitHub truncou a árvore durante a verificação pós-publicação."
                )
            persisted_entries = {
                str(item.get("path")): str(item.get("sha"))
                for item in verified_tree.get("tree", [])
                if isinstance(item, dict)
            }
            missing_entries = [
                entry["path"] for entry in entries
                if persisted_entries.get(entry["path"]) != entry["sha"]
            ]
            if missing_entries:
                preview = ", ".join(missing_entries[:5])
                raise RuntimeError(
                    "GitHub confirmou o commit, mas a leitura posterior não encontrou "
                    f"todos os blobs publicados: {preview}"
                )
            return commit_sha
        except RuntimeError as exc:
            if "HTTP 409" not in str(exc) and "HTTP 422" not in str(exc):
                raise
            if attempt == 2:
                raise RuntimeError("A branch mudou repetidamente; publique novamente.") from exc
    raise RuntimeError("Não foi possível finalizar o commit da auditoria.")


def publish_viewer_session(
    session_dir: str | Path,
    *,
    environ: Mapping[str, str] | None = None,
    request_fn: Callable[[str, str, Mapping[str, Any] | None], dict[str, Any]] | None = None,
    progress: Callable[[str], None] | None = None,
    require_complete_audit: bool = False,
) -> dict[str, Any]:
    """Publish a finalized Viewer session as readable, integrity-indexed Git blobs."""
    env = os.environ if environ is None else environ
    config = PublicationConfig.from_env(env)
    request = request_fn or (
        lambda method, path, payload=None: _github_request(config, method, path, payload)
    )
    owner, repository = config.repository.split("/", 1)
    repository_path = f"/repos/{owner}/{repository}"

    notify = progress or (lambda _message: None)
    notify("Validando acesso ao repositório privado…")
    repository_info = request("GET", repository_path, None)
    if repository_info.get("private") is not True:
        raise ValueError(
            "O destino da auditoria não é privado. A publicação foi bloqueada para evitar expor logs."
        )

    root = Path(session_dir).expanduser().resolve()
    metadata_path = root / "metadata.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.is_file() else {}
    session_manifest = validate_session_artifact_manifest(root / "viewer_artifacts.manifest.json")
    match_id = str(session_manifest.get("session_id") or metadata.get("match_id") or root.name)
    if not MATCH_ID_PATTERN.fullmatch(match_id):
        raise ValueError("match_id contém caracteres inválidos para publicação.")

    source_revision = env.get("GITHUB_SHA") or _detect_source_revision()
    if require_complete_audit:
        notify("Validando todos os relatórios e documentos da auditoria…")
        _validate_complete_audit_bundle(root)
    notify("Validando manifesto e arquivos da sessão…")
    files = _read_session_files(root)
    total_parts_estimate = sum(
        max(1, (size + MAX_PART_SOURCE_BYTES - 1) // MAX_PART_SOURCE_BYTES)
        for _, _, _, _, size in files
    )
    notify(f"{len(files)} arquivos validados; preparando aproximadamente {total_parts_estimate} partes…")
    snapshot_identity = {
        "match_id": match_id,
        "source_revision": source_revision,
        "files": [
            {"path": name, "sha256": digest, "size_bytes": size, "encoding": encoding}
            for name, _, digest, encoding, size in files
        ],
    }
    snapshot_id = hashlib.sha256(
        json.dumps(snapshot_identity, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    snapshot_root = f"sessions/{match_id}/{snapshot_id}"
    entries: list[dict[str, str]] = []
    published_files = []
    total_bytes = 0
    part_count = 0

    for file_index, (relative, path, expected_digest, encoding, expected_size) in enumerate(files, start=1):
        notify(f"Enviando arquivo {file_index}/{len(files)}: {relative} ({part_count} partes concluídas)")
        before = path.stat()
        path_key = hashlib.sha256(relative.encode("utf-8")).hexdigest()[:20]
        parts = []
        file_digest = hashlib.sha256()
        source_size = 0

        for index, (source_bytes, stored_bytes) in enumerate(_iter_source_parts(path, encoding), start=1):
            notify(f"Enviando arquivo {file_index}/{len(files)}: {relative} · parte {index} · {part_count + 1}/{total_parts_estimate}")
            file_digest.update(source_bytes)
            source_size += len(source_bytes)
            part_path = f"{snapshot_root}/files/{path_key}/part-{index:06d}.txt"
            blob_sha = _upload_blob(request, repository_path, stored_bytes)
            entries.append({
                "path": part_path,
                "mode": "100644",
                "type": "blob",
                "sha": blob_sha,
            })
            parts.append({
                "path": part_path,
                "source_size_bytes": len(source_bytes),
                "stored_size_bytes": len(stored_bytes),
                "sha256": hashlib.sha256(source_bytes).hexdigest(),
            })
            part_count += 1

        after = path.stat()
        if (
            source_size != expected_size
            or file_digest.hexdigest() != expected_digest
            or before.st_size != after.st_size
            or before.st_mtime_ns != after.st_mtime_ns
        ):
            raise ValueError(f"Arquivo da sessão mudou durante a publicação: {relative}")

        published_files.append({
            "path": relative,
            "size_bytes": source_size,
            "sha256": expected_digest,
            "encoding": encoding,
            "parts": parts,
        })
        total_bytes += source_size

    publication_manifest = {
        "format": PUBLICATION_FORMAT,
        "schema_version": PUBLICATION_SCHEMA_VERSION,
        "match_id": match_id,
        "snapshot_id": snapshot_id,
        "source_revision": source_revision,
        "session_manifest": "viewer_artifacts.manifest.json",
        "file_count": len(published_files),
        "part_count": part_count,
        "total_source_bytes": total_bytes,
        "files": published_files,
    }
    manifest_path = f"{snapshot_root}/publication_manifest.json"
    manifest_bytes = (
        json.dumps(publication_manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    ).encode("utf-8")
    manifest_sha = _upload_blob(request, repository_path, manifest_bytes)
    entries.append({"path": manifest_path, "mode": "100644", "type": "blob", "sha": manifest_sha})

    latest_pointer = {
        "format": PUBLICATION_FORMAT,
        "match_id": match_id,
        "snapshot_id": snapshot_id,
        "manifest": manifest_path,
        "source_revision": source_revision,
        "file_count": len(published_files),
        "part_count": part_count,
        "total_source_bytes": total_bytes,
    }
    latest_path = f"sessions/{match_id}/latest.json"
    latest_bytes = (json.dumps(latest_pointer, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    latest_sha = _upload_blob(request, repository_path, latest_bytes)
    entries.append({"path": latest_path, "mode": "100644", "type": "blob", "sha": latest_sha})

    notify("Arquivos enviados. Finalizando commit e atualizando a branch do repositório…")
    commit_sha = _commit_snapshot(
        config, request, entries, match_id, snapshot_id
    )
    notify("Commit confirmado pelo GitHub; publicação concluída.")
    base_url = f"https://github.com/{config.repository}/blob/{urllib.parse.quote(config.branch, safe='/')}"
    return {
        "match_id": match_id,
        "repository": config.repository,
        "branch": config.branch,
        "snapshot_id": snapshot_id,
        "commit_sha": commit_sha,
        "manifest_path": manifest_path,
        "latest_path": latest_path,
        "manifest_url": f"{base_url}/{manifest_path}",
        "latest_url": f"{base_url}/{latest_path}",
        "file_count": len(published_files),
        "part_count": part_count,
        "total_source_bytes": total_bytes,
        "source_revision": source_revision,
    }
