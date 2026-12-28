from __future__ import annotations

import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

from viewer.audit_pipeline import _write_ppo_export_manifest, export_existing_context_markdown


class AuditArtifactPublicationPolicyTests(unittest.TestCase):
    def test_ppo_manifest_keeps_raw_jsonl_local_and_records_hash_and_count(self):
        with tempfile.TemporaryDirectory() as temporary:
            export_dir = Path(temporary)
            jsonl = export_dir / "ppo_decision_logits.jsonl"
            jsonl.write_bytes(b'{"decision":1}\n{"decision":2}\n')
            report = export_dir / "ppo_decision_logits.md"
            report.write_text("# PPO evidence\n- SQLite schema: 7\n", encoding="utf-8")

            result = _write_ppo_export_manifest(export_dir)

            manifest = (export_dir / "ppo_export_manifest.md").read_text(encoding="utf-8")
            digest = hashlib.sha256(jsonl.read_bytes()).hexdigest()
            self.assertEqual(result["file_count"], 1)
            self.assertEqual(result["local_artifacts"][0]["record_count"], 2)
            self.assertEqual(result["local_artifacts"][0]["sha256"], digest)
            self.assertIn("Evidências locais não versionadas", manifest)
            self.assertIn("| ppo_decision_logits.jsonl | 2 |", manifest)
            self.assertIn(digest, manifest)
            self.assertNotIn("| ppo_decision_logits.jsonl |", manifest.split("## Evidências locais")[0])
            self.assertTrue(jsonl.is_file(), "raw evidence must remain available in the local session")
            self.assertIn("SQLite schema: 7", report.read_text(encoding="utf-8"))

    def test_rebuilding_markdown_keeps_existing_local_jsonl_when_sqlite_is_missing(self):
        with tempfile.TemporaryDirectory() as temporary:
            session = Path(temporary)
            audit_dir = session / "audit"
            audit_dir.mkdir()
            (audit_dir / "audit_contexto_compacto_index.md").write_text(
                "# Existing audit\\n", encoding="utf-8"
            )
            exports_dir = session / "audit_exports"
            exports_dir.mkdir()
            raw = exports_dir / "ppo_decision_logits.jsonl"
            raw_bytes = b'{"decision":1}\\n{"decision":2}\\n'
            raw.write_bytes(raw_bytes)

            result = export_existing_context_markdown(session)

            preserved = exports_dir / "ppo_decision_logits.jsonl"
            self.assertTrue(preserved.is_file())
            self.assertEqual(preserved.read_bytes(), raw_bytes)
            self.assertEqual(result["ppo_export"]["status"], "unavailable")
            manifest = (exports_dir / "ppo_export_manifest.md").read_text(encoding="utf-8")
            self.assertIn(hashlib.sha256(raw_bytes).hexdigest(), manifest)
            self.assertIn("| ppo_decision_logits.jsonl | 2 |", manifest)

    def test_gitignore_excludes_raw_session_artifacts_but_keeps_markdown(self):
        repository_root = Path(__file__).resolve().parents[1]
        candidates = [
            "viewer/sessions/example/player_1_log.tft",
            "viewer/sessions/example/audit_exports/ppo_decision_logits.jsonl",
            "viewer/sessions/example/audit/audit_economia.md",
        ]
        checked = subprocess.run(
            ["git", "check-ignore", "--no-index", "--stdin"],
            cwd=repository_root,
            input="\n".join(candidates) + "\n",
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(checked.returncode, 0, checked.stderr)
        ignored = set(checked.stdout.splitlines())
        self.assertIn(candidates[0], ignored)
        self.assertIn(candidates[1], ignored)
        self.assertNotIn(candidates[2], ignored)

    def test_no_raw_viewer_session_exports_are_tracked(self):
        repository_root = Path(__file__).resolve().parents[1]
        tracked = subprocess.run(
            ["git", "ls-files", "viewer/sessions"],
            cwd=repository_root,
            text=True,
            capture_output=True,
            check=True,
        )
        raw = [
            path for path in tracked.stdout.splitlines()
            if Path(path).suffix.casefold() in {".tft", ".jsonl"}
        ]
        self.assertEqual(raw, [], f"raw session artifacts must remain local: {raw}")


if __name__ == "__main__":
    unittest.main()
