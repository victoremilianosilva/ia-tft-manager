from __future__ import annotations

import ast
import json
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

from viewer.audit_publication import (
    build_audit_bundle,
    download_and_verify_dispatch_bundle,
    publish_viewer_session,
    verify_audit_bundle,
)
from viewer.partitioned_artifacts import write_session_artifact_manifest


def _make_session(root: Path) -> bytes:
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
    write_session_artifact_manifest(root)
    return raw


class FakeS3:
    def __init__(self):
        self.objects = {}
        self.uploads = []

    def upload_file(self, filename, bucket, key, **kwargs):
        self.objects[(bucket, key)] = Path(filename).read_bytes()
        self.uploads.append((bucket, key, kwargs))

    def download_file(self, bucket, key, filename):
        Path(filename).write_bytes(self.objects[(bucket, key)])


class ViewerAuditPublicationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.session_dir = self.root / "session"
        self.raw_sidecar = _make_session(self.session_dir)

    def tearDown(self):
        self.temporary.cleanup()

    def _environment(self):
        return {
            "TFT_VIEWER_AUDIT_S3_BUCKET": "private-audit",
            "TFT_VIEWER_AUDIT_S3_ACCESS_KEY_ID": "access",
            "TFT_VIEWER_AUDIT_S3_SECRET_ACCESS_KEY": "secret",
            "TFT_VIEWER_AUDIT_S3_ENDPOINT_URL": "https://storage.example.test",
            "TFT_VIEWER_AUDIT_S3_REGION": "auto",
            "TFT_VIEWER_AUDIT_OBJECT_PREFIX": "private/tft-audits",
            "TFT_VIEWER_AUDIT_GITHUB_REPOSITORY": "owner/repository",
            "TFT_VIEWER_AUDIT_GITHUB_TOKEN": "never-log-this-token",
            "GITHUB_SHA": "a" * 40,
        }

    def test_bundle_preserves_all_source_bytes_and_manifest_inventory(self):
        bundle_path = self.root / "bundle.zip"
        result = build_audit_bundle(self.session_dir, bundle_path, source_revision="b" * 40)

        self.assertEqual(result["match_id"], "viewer-publish-test")
        manifest = verify_audit_bundle(bundle_path)
        self.assertEqual(manifest["source_revision"], "b" * 40)
        self.assertIn("composition_diagnostics.jsonl", {
            item["path"] for item in manifest["files"]
        })
        with zipfile.ZipFile(bundle_path) as archive:
            self.assertEqual(
                archive.read("composition_diagnostics.jsonl"),
                self.raw_sidecar,
            )

    def test_corrupt_bundle_member_is_rejected(self):
        bundle_path = self.root / "bundle.zip"
        build_audit_bundle(self.session_dir, bundle_path)
        corrupted = self.root / "corrupted.zip"
        with zipfile.ZipFile(bundle_path, "r") as source, zipfile.ZipFile(
            corrupted, "w", compression=zipfile.ZIP_DEFLATED
        ) as target:
            for info in source.infolist():
                payload = source.read(info.filename)
                if info.filename == "composition_diagnostics.jsonl":
                    payload += b"corruption"
                target.writestr(info.filename, payload)
        with self.assertRaisesRegex(ValueError, "Integridade divergente"):
            verify_audit_bundle(corrupted)

    def test_incomplete_root_manifest_is_rejected_before_packaging(self):
        (self.session_dir / "composition_diagnostics.jsonl").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            build_audit_bundle(self.session_dir, self.root / "bundle.zip")

    def test_publish_uploads_bundle_then_dispatches_only_metadata(self):
        storage = FakeS3()
        dispatched = []
        result = publish_viewer_session(
            self.session_dir,
            environ=self._environment(),
            s3_client=storage,
            dispatch_fn=lambda repository, token, payload: dispatched.append(
                (repository, token, dict(payload))
            ),
        )

        self.assertEqual(len(storage.uploads), 1)
        self.assertEqual(len(dispatched), 1)
        repository, token, payload = dispatched[0]
        self.assertEqual(repository, "owner/repository")
        self.assertEqual(token, "never-log-this-token")
        self.assertEqual(payload["match_id"], "viewer-publish-test")
        self.assertEqual(payload["sha256"], result["sha256"])
        self.assertTrue(payload["object_key"].startswith("private/tft-audits/"))
        self.assertNotIn("token", json.dumps(payload).lower())
        self.assertIn(("private-audit", payload["object_key"]), storage.objects)

    def test_github_bridge_downloads_and_revalidates_the_bundle(self):
        storage = FakeS3()
        published = publish_viewer_session(
            self.session_dir,
            environ=self._environment(),
            s3_client=storage,
            dispatch_fn=lambda *_: None,
        )
        destination = self.root / "downloaded.zip"
        received = download_and_verify_dispatch_bundle(
            {
                "match_id": published["match_id"],
                "object_key": published["object_key"],
                "sha256": published["sha256"],
                "size_bytes": published["size_bytes"],
            },
            destination,
            environ=self._environment(),
            s3_client=storage,
        )
        self.assertTrue(destination.is_file())
        self.assertEqual(received["sha256"], published["sha256"])
        self.assertEqual(verify_audit_bundle(destination)["match_id"], "viewer-publish-test")

    def test_bridge_rejects_path_traversal_and_wrong_prefix(self):
        from viewer.audit_publication import StorageConfig, _validate_dispatch_payload

        storage = StorageConfig.from_env(self._environment())
        with self.assertRaises(ValueError):
            _validate_dispatch_payload({
                "match_id": "viewer-publish-test",
                "object_key": "private/other/../bundle.zip",
                "sha256": "a" * 64,
                "size_bytes": 10,
            }, storage)

    def test_missing_configuration_fails_without_touching_session(self):
        with self.assertRaisesRegex(ValueError, "Configuração de armazenamento ausente"):
            publish_viewer_session(
                self.session_dir,
                environ={},
                s3_client=FakeS3(),
                dispatch_fn=lambda *_: None,
            )
        self.assertEqual(
            (self.session_dir / "composition_diagnostics.jsonl").read_bytes(),
            self.raw_sidecar,
        )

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
