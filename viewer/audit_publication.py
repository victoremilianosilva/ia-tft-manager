"""Private, lossless publication of completed Viewer audit sessions.

This module is imported only by the desktop Viewer. boto3 is loaded lazily so
training, PPO, rollout and checkpoint code never acquire this dependency.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tempfile
import urllib.error
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Mapping

from viewer.partitioned_artifacts import validate_session_artifact_manifest

BUNDLE_FORMAT = "tft_viewer_audit_bundle"
BUNDLE_SCHEMA_VERSION = 1
DEFAULT_OBJECT_PREFIX = "tft-viewer-audits"
DEFAULT_MULTIPART_THRESHOLD = 64 * 1024 * 1024
DEFAULT_MULTIPART_CHUNK = 16 * 1024 * 1024
MATCH_ID_PATTERN = re.compile(r"^[A-Za-z0-9._-]{1,128}$")
SHA256_PATTERN = re.compile(r"^[a-f0-9]{64}$")


@dataclass(frozen=True)
class StorageConfig:
    bucket: str
    endpoint_url: str | None
    region: str
    access_key_id: str
    secret_access_key: str
    object_prefix: str = DEFAULT_OBJECT_PREFIX

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> "StorageConfig":
        env = os.environ if environ is None else environ
        required = {
            "TFT_VIEWER_AUDIT_S3_BUCKET": env.get("TFT_VIEWER_AUDIT_S3_BUCKET", "").strip(),
            "TFT_VIEWER_AUDIT_S3_ACCESS_KEY_ID": env.get("TFT_VIEWER_AUDIT_S3_ACCESS_KEY_ID", "").strip(),
            "TFT_VIEWER_AUDIT_S3_SECRET_ACCESS_KEY": env.get("TFT_VIEWER_AUDIT_S3_SECRET_ACCESS_KEY", "").strip(),
        }
        missing = [name for name, value in required.items() if not value]
        if missing:
            raise ValueError(
                "Configuração de armazenamento ausente no Viewer: " + ", ".join(missing)
            )
        prefix = env.get("TFT_VIEWER_AUDIT_OBJECT_PREFIX", DEFAULT_OBJECT_PREFIX).strip().strip("/")
        if not prefix or any(part in {".", ".."} for part in prefix.split("/")):
            raise ValueError("Prefixo de armazenamento inválido.")
        return cls(
            bucket=required["TFT_VIEWER_AUDIT_S3_BUCKET"],
            endpoint_url=env.get("TFT_VIEWER_AUDIT_S3_ENDPOINT_URL", "").strip() or None,
            region=env.get("TFT_VIEWER_AUDIT_S3_REGION", "auto").strip() or "auto",
            access_key_id=required["TFT_VIEWER_AUDIT_S3_ACCESS_KEY_ID"],
            secret_access_key=required["TFT_VIEWER_AUDIT_S3_SECRET_ACCESS_KEY"],
            object_prefix=prefix,
        )


@dataclass(frozen=True)
class PublicationConfig:
    storage: StorageConfig
    github_repository: str
    github_token: str

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> "PublicationConfig":
        env = os.environ if environ is None else environ
        storage = StorageConfig.from_env(env)
        repository = env.get("TFT_VIEWER_AUDIT_GITHUB_REPOSITORY", "").strip()
        token = env.get("TFT_VIEWER_AUDIT_GITHUB_TOKEN", "").strip()
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
            raise ValueError("TFT_VIEWER_AUDIT_GITHUB_REPOSITORY deve ser owner/repository.")
        if not token:
            raise ValueError("TFT_VIEWER_AUDIT_GITHUB_TOKEN não foi configurado no Viewer.")
        return cls(storage=storage, github_repository=repository, github_token=token)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _sha256_stream(stream) -> tuple[str, int]:
    digest = hashlib.sha256()
    size = 0
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(chunk)
        size += len(chunk)
    return digest.hexdigest(), size


def _safe_archive_name(name: str) -> str:
    if not isinstance(name, str) or not name or "\\" in name:
        raise ValueError("Nome de arquivo inválido no pacote de auditoria.")
    path = PurePosixPath(name)
    if (
        path.is_absolute()
        or path.as_posix() != name
        or any(part in {"", ".", ".."} for part in path.parts)
    ):
        raise ValueError("Caminho inseguro no pacote de auditoria.")
    if path.parts and ":" in path.parts[0]:
        raise ValueError("Caminho absoluto não permitido no pacote de auditoria.")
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


def build_audit_bundle(
    session_dir: str | Path,
    output_path: str | Path,
    *,
    source_revision: str | None = None,
) -> dict[str, Any]:
    """Build a byte-preserving ZIP after validating the Viewer root manifest."""
    root = Path(session_dir).expanduser().resolve()
    manifest_path = root / "viewer_artifacts.manifest.json"
    if not root.is_dir() or not manifest_path.is_file():
        raise FileNotFoundError("Sessão Viewer sem viewer_artifacts.manifest.json.")
    root_manifest = validate_session_artifact_manifest(manifest_path)
    metadata_path = root / "metadata.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.is_file() else {}
    match_id = str(root_manifest.get("session_id") or metadata.get("match_id") or root.name)
    if not MATCH_ID_PATTERN.fullmatch(match_id):
        raise ValueError("match_id contém caracteres inválidos para publicação.")

    files: list[tuple[str, Path]] = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Link simbólico não pode ser publicado: {path.relative_to(root)}")
        if not path.is_file():
            continue
        relative = _safe_archive_name(path.relative_to(root).as_posix())
        if relative == "bundle_manifest.json":
            raise ValueError("A sessão usa um nome reservado: bundle_manifest.json.")
        if path.name.endswith((".tmp", ".temp")):
            raise ValueError(f"Arquivo temporário impede publicação íntegra: {relative}")
        files.append((relative, path))
    if "viewer_artifacts.manifest.json" not in {name for name, _ in files}:
        raise ValueError("Manifesto raiz não está incluído no pacote.")

    inventory = []
    for relative, path in files:
        inventory.append({
            "path": relative,
            "size_bytes": path.stat().st_size,
            "sha256": _sha256_file(path),
        })
    bundle_manifest = {
        "format": BUNDLE_FORMAT,
        "schema_version": BUNDLE_SCHEMA_VERSION,
        "match_id": match_id,
        "source_revision": source_revision or os.environ.get("GITHUB_SHA", "unknown"),
        "session_manifest": "viewer_artifacts.manifest.json",
        "session_termination": root_manifest.get("termination"),
        "file_count": len(inventory),
        "total_uncompressed_bytes": sum(item["size_bytes"] for item in inventory),
        "files": inventory,
    }

    destination = Path(output_path).expanduser().resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(
        destination, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=6,
        allowZip64=True,
    ) as archive:
        for relative, path in files:
            archive.write(path, arcname=relative)
        archive.writestr(
            "bundle_manifest.json",
            (json.dumps(bundle_manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8"),
        )

    verified = verify_audit_bundle(destination)
    return {
        "path": destination,
        "match_id": match_id,
        "sha256": _sha256_file(destination),
        "size_bytes": destination.stat().st_size,
        "file_count": verified["file_count"],
        "source_revision": bundle_manifest["source_revision"],
    }


def verify_audit_bundle(bundle_path: str | Path) -> dict[str, Any]:
    """Verify ZIP safety, every source byte hash, and the embedded session manifest."""
    path = Path(bundle_path)
    with zipfile.ZipFile(path, "r") as archive:
        infos = [info for info in archive.infolist() if not info.is_dir()]
        names = [_safe_archive_name(info.filename) for info in infos]
        if len(names) != len(set(names)):
            raise ValueError("Pacote contém caminhos duplicados.")
        if "bundle_manifest.json" not in names:
            raise ValueError("Pacote sem bundle_manifest.json.")
        try:
            bundle_manifest = json.loads(archive.read("bundle_manifest.json").decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("Manifesto do pacote inválido.") from exc
        if (
            bundle_manifest.get("format") != BUNDLE_FORMAT
            or bundle_manifest.get("schema_version") != BUNDLE_SCHEMA_VERSION
        ):
            raise ValueError("Formato/schema do pacote não suportado.")
        declared = bundle_manifest.get("files")
        if not isinstance(declared, list):
            raise ValueError("Inventário de arquivos do pacote inválido.")
        expected = {}
        for item in declared:
            if not isinstance(item, dict):
                raise ValueError("Entrada inválida no inventário do pacote.")
            name = _safe_archive_name(item.get("path"))
            if name in expected or not SHA256_PATTERN.fullmatch(str(item.get("sha256", ""))):
                raise ValueError("Inventário contém caminho duplicado ou SHA-256 inválido.")
            expected[name] = item
        actual = set(names) - {"bundle_manifest.json"}
        if actual != set(expected):
            raise ValueError("Pacote incompleto ou contém arquivos não indexados.")
        if int(bundle_manifest.get("file_count", -1)) != len(expected):
            raise ValueError("Contagem de arquivos divergente no pacote.")

        info_by_name = {info.filename: info for info in infos}
        with tempfile.TemporaryDirectory(prefix="tft-audit-verify-") as temporary:
            extraction_root = Path(temporary)
            for name, item in expected.items():
                info = info_by_name[name]
                with archive.open(info, "r") as source:
                    digest, size = _sha256_stream(source)
                if size != int(item.get("size_bytes", -1)) or digest != item["sha256"]:
                    raise ValueError(f"Integridade divergente no arquivo do pacote: {name}")
                target = extraction_root.joinpath(*PurePosixPath(name).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(info, "r") as source, target.open("wb") as output:
                    for chunk in iter(lambda: source.read(1024 * 1024), b""):
                        output.write(chunk)
            session_manifest = extraction_root / "viewer_artifacts.manifest.json"
            if not session_manifest.is_file():
                raise ValueError("Pacote sem manifesto raiz da sessão Viewer.")
            validate_session_artifact_manifest(session_manifest)
        total = sum(int(item["size_bytes"]) for item in expected.values())
        if total != int(bundle_manifest.get("total_uncompressed_bytes", -1)):
            raise ValueError("Tamanho total divergente no inventário do pacote.")
        return bundle_manifest


def _create_s3_client(storage: StorageConfig):
    try:
        import boto3
    except ImportError as exc:
        raise RuntimeError(
            "Dependência boto3 ausente. Instale viewer/requirements.txt no ambiente do Viewer."
        ) from exc
    return boto3.client(
        "s3",
        endpoint_url=storage.endpoint_url,
        region_name=storage.region,
        aws_access_key_id=storage.access_key_id,
        aws_secret_access_key=storage.secret_access_key,
    )


def _dispatch_repository_event(
    repository: str,
    token: str,
    payload: Mapping[str, Any],
) -> None:
    body = json.dumps({
        "event_type": "viewer_audit_published",
        "client_payload": dict(payload),
    }).encode("utf-8")
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repository}/dispatches",
        data=body,
        method="POST",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "TFT-Viewer-Audit-Publisher",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            if response.status != 204:
                raise RuntimeError(f"GitHub repository_dispatch retornou HTTP {response.status}.")
    except urllib.error.HTTPError as exc:
        raise RuntimeError(
            f"GitHub repository_dispatch falhou com HTTP {exc.code}; verifique o token e a permissão Contents: write."
        ) from None
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Não foi possível alcançar o GitHub: {exc.reason}") from None


def publish_viewer_session(
    session_dir: str | Path,
    *,
    environ: Mapping[str, str] | None = None,
    s3_client=None,
    dispatch_fn: Callable[[str, str, Mapping[str, Any]], None] | None = None,
) -> dict[str, Any]:
    """Package, upload and dispatch a finalized session. Intended for Viewer UI only."""
    env = os.environ if environ is None else environ
    config = PublicationConfig.from_env(env)
    bundle_directory = tempfile.TemporaryDirectory(prefix="tft-viewer-audit-")
    try:
        bundle_path = Path(bundle_directory.name) / "viewer-audit-bundle.zip"
        bundle = build_audit_bundle(
            session_dir,
            bundle_path,
            source_revision=env.get("GITHUB_SHA") or _detect_source_revision(),
        )
        client = s3_client or _create_s3_client(config.storage)
        object_key = (
            f"{config.storage.object_prefix}/{bundle['match_id']}/{bundle['sha256']}.zip"
        )
        extra_args = {
            "ContentType": "application/zip",
            "Metadata": {
                "sha256": bundle["sha256"],
                "match-id": bundle["match_id"],
            },
        }
        if s3_client is None:
            from boto3.s3.transfer import TransferConfig
            client.upload_file(
                str(bundle_path), config.storage.bucket, object_key,
                ExtraArgs=extra_args,
                Config=TransferConfig(
                    multipart_threshold=DEFAULT_MULTIPART_THRESHOLD,
                    multipart_chunksize=DEFAULT_MULTIPART_CHUNK,
                    max_concurrency=4,
                    use_threads=True,
                ),
            )
        else:
            client.upload_file(
                str(bundle_path), config.storage.bucket, object_key,
                ExtraArgs=extra_args,
            )
        payload = {
            "match_id": bundle["match_id"],
            "object_key": object_key,
            "sha256": bundle["sha256"],
            "size_bytes": bundle["size_bytes"],
            "source_revision": bundle["source_revision"],
        }
        dispatch = dispatch_fn or _dispatch_repository_event
        dispatch(config.github_repository, config.github_token, payload)
        return {
            **payload,
            "bucket": config.storage.bucket,
            "file_count": bundle["file_count"],
            "repository": config.github_repository,
        }
    finally:
        bundle_directory.cleanup()


def _validate_dispatch_payload(payload: Mapping[str, Any], storage: StorageConfig) -> dict[str, Any]:
    match_id = str(payload.get("match_id", ""))
    object_key = str(payload.get("object_key", ""))
    digest = str(payload.get("sha256", ""))
    size = payload.get("size_bytes")
    expected_prefix = f"{storage.object_prefix}/"
    if not MATCH_ID_PATTERN.fullmatch(match_id):
        raise ValueError("match_id inválido no evento GitHub.")
    if not object_key.startswith(expected_prefix) or not object_key.endswith(f"/{digest}.zip"):
        raise ValueError("object_key fora do prefixo permitido.")
    key_parts = PurePosixPath(object_key).parts
    if any(part in {"", ".", ".."} for part in key_parts) or "\\" in object_key:
        raise ValueError("object_key contém caminho inseguro.")
    if not SHA256_PATTERN.fullmatch(digest):
        raise ValueError("SHA-256 inválido no evento GitHub.")
    if type(size) is not int or size <= 0:
        raise ValueError("Tamanho inválido no evento GitHub.")
    if key_parts[-2] != match_id:
        raise ValueError("match_id não corresponde à chave do objeto.")
    return {"match_id": match_id, "object_key": object_key, "sha256": digest, "size_bytes": size}


def download_and_verify_dispatch_bundle(
    payload: Mapping[str, Any],
    destination: str | Path,
    *,
    environ: Mapping[str, str] | None = None,
    s3_client=None,
) -> dict[str, Any]:
    """GitHub Actions bridge: download from private storage and verify before artifact upload."""
    env = os.environ if environ is None else environ
    storage = StorageConfig.from_env(env)
    event = _validate_dispatch_payload(payload, storage)
    client = s3_client or _create_s3_client(storage)
    output = Path(destination).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    client.download_file(storage.bucket, event["object_key"], str(output))
    if output.stat().st_size != event["size_bytes"]:
        output.unlink(missing_ok=True)
        raise ValueError("Tamanho do bundle diverge do evento GitHub.")
    if _sha256_file(output) != event["sha256"]:
        output.unlink(missing_ok=True)
        raise ValueError("SHA-256 do bundle diverge do evento GitHub.")
    manifest = verify_audit_bundle(output)
    if manifest.get("match_id") != event["match_id"]:
        output.unlink(missing_ok=True)
        raise ValueError("match_id do bundle diverge do evento GitHub.")
    return {
        **event,
        "path": str(output),
        "file_count": manifest["file_count"],
        "source_revision": manifest.get("source_revision", "unknown"),
    }


def _receive_github_actions_event() -> int:
    payload_text = os.environ.get("VIEWER_AUDIT_PAYLOAD", "")
    destination = os.environ.get("VIEWER_AUDIT_DOWNLOAD_PATH", "")
    if not payload_text or not destination:
        raise SystemExit("VIEWER_AUDIT_PAYLOAD e VIEWER_AUDIT_DOWNLOAD_PATH são obrigatórios.")
    try:
        payload = json.loads(payload_text)
    except json.JSONDecodeError as exc:
        raise SystemExit("Payload do evento Viewer inválido.") from exc
    result = download_and_verify_dispatch_bundle(payload, destination)
    print(json.dumps({
        "match_id": result["match_id"],
        "sha256": result["sha256"],
        "size_bytes": result["size_bytes"],
        "file_count": result["file_count"],
        "source_revision": result["source_revision"],
        "verified": True,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(_receive_github_actions_event())
