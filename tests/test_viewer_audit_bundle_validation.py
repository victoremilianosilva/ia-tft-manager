from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.validate_viewer_audit_bundle import canonical_markdown_digest, validate_bundle


class ViewerAuditBundleValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def _manifest(self, file: Path, canonical: bytes) -> None:
        relative = file.relative_to(self.root).as_posix()
        digest = hashlib.sha256(canonical).hexdigest()
        self.root.joinpath("audit_bundle_manifest.md").write_text(
            "# Manifest\n\n| Arquivo | Bytes | SHA-256 | Modificado (ns) |\n"
            "|---|---:|---|---:|\n"
            f"| {relative} | {len(canonical)} | {digest} | 123 |\n",
            encoding="utf-8",
        )

    def test_manifest_is_portable_between_lf_and_crlf_checkouts(self):
        report = self.root / "report.md"
        report.write_bytes(b"# Header\r\n\r\nBody\r\n")
        self._manifest(report, b"# Header\n\nBody\n")
        size, digest = canonical_markdown_digest(report)
        self.assertEqual(size, len(b"# Header\n\nBody\n"))
        self.assertEqual(digest, hashlib.sha256(b"# Header\n\nBody\n").hexdigest())
        self.assertTrue(validate_bundle(self.root)["ok"])

    def test_reports_broken_relative_markdown_links(self):
        report = self.root / "report.md"
        report.write_text("# Report\n\n[missing](does-not-exist.md)\n", encoding="utf-8")
        canonical = report.read_bytes()
        self._manifest(report, canonical)
        result = validate_bundle(self.root)
        self.assertFalse(result["ok"])
        self.assertTrue(any("broken internal link" in error for error in result["errors"]))

    def test_rejects_manifest_path_escaping_bundle(self):
        report = self.root / "report.md"
        report.write_text("# Report\n", encoding="utf-8")
        self._manifest(report, report.read_bytes())
        outside = self.root.parent / "outside.md"
        outside.write_text("# Outside\n", encoding="utf-8")
        try:
            report.write_text(f"[outside]({outside})\n", encoding="utf-8")
            result = validate_bundle(self.root)
            self.assertFalse(result["ok"])
            self.assertTrue(any("link escapes audit bundle" in error for error in result["errors"]))
        finally:
            outside.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
