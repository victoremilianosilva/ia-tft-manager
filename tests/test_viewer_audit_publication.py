from __future__ import annotations

import ast
import base64
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from viewer.audit_publication import (
    MAX_PART_SOURCE_BYTES,
    PublicationConfig,
    publish_viewer_session,
)
from viewer.partitioned_artifacts import write_session_artifact_manifest


def _git_blob_sha(payload: bytes) -> str:
    header = b"blob " + str(len(payload)).encode("ascii") + b"\0"
    return hashlib.sha1(header + payload).hexdigest()


def _make_session(root: Path) -> dict[str, bytes]:
    root.mkdir(parents=True, exist_ok=True)
    (root / "metadata.json").write_text(
        json.dumps({
            "match_id": "viewer-publish-test",
            "termination_status": "completed",
            "termination_reason": "engine_finished",
        }),
        encoding="utf-8",
    )
    raw = b'{"valid":true}\nnot-json:\xff\n{"tail":3}'
    (root / "composition_diagnostics.jsonl").write_bytes(raw)
    unicode_log = ("decisão-á-雪\n" * 90000).encode("utf-8")
    (root / "large_unicode.jsonl").write_bytes(unicode_log)
    near_limit = b"x" * MAX_PART_SOURCE_BYTES
    (root / "near_limit.txt").write_bytes(near_limit)
    write_session_artifact_manifest(root)
    return {
        "composition_diagnostics.jsonl": raw,
        "large_unicode.jsonl": unicode_log,
        "near_limit.txt": near_limit,
    }


class FakeGitHub:
    """Small in-memory implementation of the Git Database endpoints used by the Viewer."""

    def __init__(self, *, private: bool = True):
        self.private = private
        self.blobs: dict[str, bytes] = {}
        self.trees: dict[str, dict[str, str]] = {"empty-tree": {}}
        self.commits = {"initial-commit": {"tree": "empty-tree"}}
        self.head = "initial-commit"
        self.write_count = 0
        self.verified_tree_reads = 0

    def __call__(self, method, path, payload=None):
        if method == "GET" and path == "/repos/owner/repository":
            return {"private": self.private}
        if method == "GET" and path == "/repos/owner/repository/git/ref/heads/main":
            return {"object": {"sha": self.head}}
        if method == "GET" and path.startswith("/repos/owner/repository/git/commits/"):
            sha = path.rsplit("/", 1)[-1]
            return {"tree": {"sha": self.commits[sha]["tree"]}}
        if method == "GET" and path.startswith("/repos/owner/repository/git/trees/"):
            sha = path.split("/git/trees/", 1)[1].split("?", 1)[0]
            self.verified_tree_reads += 1
            return {
                "truncated": False,
                "tree": [
                    {"path": name, "sha": blob_sha, "type": "blob"}
                    for name, blob_sha in self.trees[sha].items()
                ],
            }
        if method == "POST" and path == "/repos/owner/repository/git/blobs":
            raw = base64.b64decode(payload["content"])
            sha = _git_blob_sha(raw)
            self.blobs[sha] = raw
            self.write_count += 1
            return {"sha": sha}
        if method == "POST" and path == "/repos/owner/repository/git/trees":
            tree = dict(self.trees[payload["base_tree"]])
            for entry in payload["tree"]:
                tree[entry["path"]] = entry["sha"]
            sha = hashlib.sha1(
                json.dumps(sorted(tree.items()), separators=(",", ":")).encode("utf-8")
            ).hexdigest()
            self.trees[sha] = tree
            return {"sha": sha}
        if method == "POST" and path == "/repos/owner/repository/git/commits":
            sha = hashlib.sha1(
                json.dumps(payload, sort_keys=True).encode("utf-8")
            ).hexdigest()
            self.commits[sha] = {"tree": payload["tree"], "parents": payload["parents"]}
            return {"sha": sha}
        if method == "PATCH" and path == "/repos/owner/repository/git/refs/heads/main":
            self.head = payload["sha"]
            return {"ref": "refs/heads/main", "object": {"sha": self.head}}
        raise AssertionError(f"Unexpected fake GitHub request: {method} {path}")


class ViewerAuditPublicationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.session_dir = self.root / "session"
        self.original_files = _make_session(self.session_dir)
        self.environment = {
            "TFT_VIEWER_AUDIT_GITHUB_REPOSITORY": "owner/repository",
            "TFT_VIEWER_AUDIT_GITHUB_TOKEN": "never-log-this-token",
            "TFT_VIEWER_AUDIT_GITHUB_BRANCH": "main",
            "GITHUB_SHA": "a" * 40,
        }

    def tearDown(self):
        self.temporary.cleanup()

    def test_publishes_private_repository_snapshot_and_preserves_source_bytes(self):
        github = FakeGitHub()
        result = publish_viewer_session(
            self.session_dir,
            environ=self.environment,
            request_fn=github,
        )

        self.assertEqual(result["repository"], "owner/repository")
        self.assertEqual(result["branch"], "main")
        self.assertEqual(result["match_id"], "viewer-publish-test")
        self.assertEqual(result["source_revision"], "a" * 40)
        self.assertTrue(result["manifest_path"].endswith("/publication_manifest.json"))
        self.assertEqual(github.head, result["commit_sha"])
        self.assertGreaterEqual(github.verified_tree_reads, 1)

        tree = github.trees[github.commits[github.head]["tree"]]
        latest = json.loads(github.blobs[tree[result["latest_path"]]])
        self.assertEqual(latest["snapshot_id"], result["snapshot_id"])
        manifest = json.loads(github.blobs[tree[result["manifest_path"]]])
        self.assertEqual(manifest["file_count"], result["file_count"])
        self.assertGreater(manifest["part_count"], 2)

        restored = {}
        for file_entry in manifest["files"]:
            stored_parts = [
                github.blobs[tree[part["path"]]]
                for part in file_entry["parts"]
            ]
            if file_entry["encoding"] == "base64":
                restored[file_entry["path"]] = base64.b64decode(b"".join(stored_parts))
            else:
                for part in stored_parts:
                    part.decode("utf-8")
                restored[file_entry["path"]] = b"".join(stored_parts)

            self.assertEqual(
                hashlib.sha256(restored[file_entry["path"]]).hexdigest(),
                file_entry["sha256"],
            )

        for name, original in self.original_files.items():
            self.assertEqual(restored[name], original)

    def test_parts_stay_small_and_utf8_boundaries_are_preserved(self):
        github = FakeGitHub()
        result = publish_viewer_session(
            self.session_dir,
            environ=self.environment,
            request_fn=github,
        )
        tree = github.trees[github.commits[github.head]["tree"]]
        manifest = json.loads(github.blobs[tree[result["manifest_path"]]])
        large = next(item for item in manifest["files"] if item["path"] == "large_unicode.jsonl")
        self.assertGreater(len(large["parts"]), 1)
        small = next(item for item in manifest["files"] if item["path"] == "composition_diagnostics.jsonl")
        self.assertEqual(len(small["parts"]), 1)
        near_limit = next(item for item in manifest["files"] if item["path"] == "near_limit.txt")
        self.assertEqual(len(near_limit["parts"]), 1)
        self.assertEqual(near_limit["parts"][0]["source_size_bytes"], MAX_PART_SOURCE_BYTES)
        for part in large["parts"]:
            payload = github.blobs[tree[part["path"]]]
            self.assertLessEqual(len(payload), MAX_PART_SOURCE_BYTES)
            payload.decode("utf-8")

    def test_publication_reports_validation_upload_and_commit_progress(self):
        github = FakeGitHub()
        messages = []
        publish_viewer_session(
            self.session_dir,
            environ=self.environment,
            request_fn=github,
            progress=messages.append,
        )
        self.assertTrue(any("Validando acesso" in message for message in messages))
        self.assertTrue(any("arquivos validados" in message for message in messages))
        self.assertTrue(any("parte" in message for message in messages))
        self.assertTrue(any("Finalizando commit" in message for message in messages))
        self.assertEqual(messages[-1], "Commit confirmado pelo GitHub; publicação concluída.")

    def test_public_repository_is_rejected_before_any_write(self):
        github = FakeGitHub(private=False)
        with self.assertRaisesRegex(ValueError, "não é privado"):
            publish_viewer_session(
                self.session_dir,
                environ=self.environment,
                request_fn=github,
            )
        self.assertEqual(github.write_count, 0)

    def test_missing_configuration_fails_without_touching_session(self):
        with self.assertRaisesRegex(ValueError, "TOKEN"):
            publish_viewer_session(
                self.session_dir,
                environ={},
                request_fn=FakeGitHub(),
            )
        self.assertEqual(
            (self.session_dir / "composition_diagnostics.jsonl").read_bytes(),
            self.original_files["composition_diagnostics.jsonl"],
        )

    def test_configuration_rejects_unsafe_branch_names(self):
        with self.assertRaisesRegex(ValueError, "BRANCH"):
            PublicationConfig.from_env({
                "TFT_VIEWER_AUDIT_GITHUB_REPOSITORY": "owner/repository",
                "TFT_VIEWER_AUDIT_GITHUB_TOKEN": "token",
                "TFT_VIEWER_AUDIT_GITHUB_BRANCH": "../main",
            })

    def test_training_entrypoints_do_not_import_viewer_publication(self):
        project_root = Path(__file__).resolve().parents[1]
        for relative in ("scripts/train_main.py", "trainer.py"):
            source = (project_root / relative).read_text(encoding="utf-8")
            tree = ast.parse(source, filename=relative)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    self.assertFalse(
                        any(alias.name == "viewer" or alias.name.startswith("viewer.")
                            for alias in node.names),
                        f"{relative} imports Viewer code",
                    )
                elif isinstance(node, ast.ImportFrom):
                    self.assertFalse(
                        node.module == "viewer" or (node.module or "").startswith("viewer."),
                        f"{relative} imports Viewer code",
                    )


if __name__ == "__main__":
    unittest.main()



def test_viewer_runtime_has_no_github_audit_publication_path():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    main_source = (root / "viewer" / "main.py").read_text(encoding="utf-8")
    audit_source = (root / "viewer" / "audit_window.py").read_text(encoding="utf-8")

    assert "publish_viewer_session" not in main_source
    assert "AuditPublishThread" not in main_source
    assert "Gerar auditoria completa e publicar" not in main_source
    assert "publish_viewer_session" not in audit_source
    assert "Publicar auditoria existente" not in audit_source
    assert "_publish_existing_audit" not in main_source + audit_source
    assert "self.session.close()" in main_source


def test_publication_includes_verified_complete_nested_audit_documents():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as temporary:
        session_dir = Path(temporary) / "session"
        _make_session(session_dir)
        audit_dir = session_dir / "audit"
        audit_dir.mkdir()
        report_files = {
            "audit_report.json": b'{"complete":true}',
            "artifact_coverage.json": b'{"complete":true}',
            "behavioral_report.json": b'{"players":8}',
            "audit_qualidade_partida.md": b"# Relatorio completo\n",
            "audit_qualidade_partida.html": b"<html>complete</html>",
        }
        entries = []
        for name, payload in report_files.items():
            (audit_dir / name).write_bytes(payload)
            entries.append({
                "path": name,
                "size_bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
            })
        bundle = {
            "schema_version": 1,
            "format": "tft_viewer_complete_audit_bundle",
            "file_count": len(entries),
            "total_bytes": sum(item["size_bytes"] for item in entries),
            "files": entries,
        }
        (audit_dir / "audit_bundle_manifest.json").write_text(
            json.dumps(bundle), encoding="utf-8"
        )
        write_session_artifact_manifest(session_dir)
        github = FakeGitHub()
        environment = {
            "TFT_VIEWER_AUDIT_GITHUB_REPOSITORY": "owner/repository",
            "TFT_VIEWER_AUDIT_GITHUB_TOKEN": "never-log-this-token",
            "TFT_VIEWER_AUDIT_GITHUB_BRANCH": "main",
        }
        result = publish_viewer_session(
            session_dir,
            environ=environment,
            request_fn=github,
            require_complete_audit=True,
        )
        tree = github.trees[github.commits[github.head]["tree"]]
        manifest = json.loads(github.blobs[tree[result["manifest_path"]]])
        published_paths = {entry["path"] for entry in manifest["files"]}
        assert {
            f"audit/{name}" for name in report_files
        }.issubset(published_paths)
        assert "audit/audit_bundle_manifest.json" in published_paths


def test_publication_can_require_audit_bundle_and_rejects_missing_reports():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as temporary:
        session_dir = Path(temporary) / "session"
        _make_session(session_dir)
        environment = {
            "TFT_VIEWER_AUDIT_GITHUB_REPOSITORY": "owner/repository",
            "TFT_VIEWER_AUDIT_GITHUB_TOKEN": "never-log-this-token",
            "TFT_VIEWER_AUDIT_GITHUB_BRANCH": "main",
        }
        with unittest.TestCase().assertRaisesRegex(
            ValueError, "Pacote completo da auditoria ausente"
        ):
            publish_viewer_session(
                session_dir,
                environ=environment,
                request_fn=FakeGitHub(),
                require_complete_audit=True,
            )



def test_existing_audit_publication_requires_complete_bundle_and_does_not_regenerate():
    import tempfile
    from pathlib import Path


    with tempfile.TemporaryDirectory() as temporary:
        session_dir = Path(temporary) / "session"
        _make_session(session_dir)
        audit_dir = session_dir / "audit"
        audit_dir.mkdir()
        report_files = {
            "audit_report.json": b'{"complete":true}',
            "artifact_coverage.json": b'{"complete":true}',
            "behavioral_report.json": b'{"players":8}',
            "audit_qualidade_partida.md": b"# Complete\\n",
            "audit_qualidade_partida.html": b"<html>complete</html>",
        }
        entries = []
        for name, payload in report_files.items():
            (audit_dir / name).write_bytes(payload)
            entries.append({
                "path": name,
                "size_bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
            })
        bundle = {
            "schema_version": 1,
            "format": "tft_viewer_complete_audit_bundle",
            "file_count": len(entries),
            "total_bytes": sum(item["size_bytes"] for item in entries),
            "files": entries,
        }
        (audit_dir / "audit_bundle_manifest.json").write_text(
            json.dumps(bundle), encoding="utf-8"
        )
        write_session_artifact_manifest(session_dir)

        # The UI path is wired to the no-regeneration mode. The publisher itself
        # performs strict bundle/hash validation before writing any Git objects.
        from viewer.audit_publication import _validate_complete_audit_bundle
        validated = _validate_complete_audit_bundle(session_dir)
        assert validated["file_count"] == len(entries)

    main_source = (
        Path(__file__).resolve().parents[1] / "viewer" / "main.py"
    ).read_text(encoding="utf-8")
    assert "if self.generate_audit:" in main_source
    assert "generate_audit=False" in main_source
    assert "require_complete_audit=True" in main_source
