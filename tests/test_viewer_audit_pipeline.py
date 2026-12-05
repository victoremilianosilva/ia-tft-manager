from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from viewer.audit_pipeline import generate_complete_audit


class CompleteAuditPipelineTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.session = Path(self.temporary.name) / "session"
        self.session.mkdir()
        (self.session / "metadata.json").write_text(
            json.dumps({"match_id": "audit-pipeline-test"}), encoding="utf-8"
        )

    def tearDown(self):
        self.temporary.cleanup()

    @staticmethod
    def _fake_auditor(command, **_kwargs):
        out_dir = Path(command[command.index("--out-dir") + 1])
        markdown_dir = Path(command[command.index("--markdown-dir") + 1])
        out_dir.mkdir(parents=True, exist_ok=True)
        markdown_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "audit_report.json").write_text(
            json.dumps({
                "execution_status": {
                    "status": "completed", "complete": True, "exit_code": 0
                },
                "summary": {"CRITICAL": 0, "HIGH": 1},
            }),
            encoding="utf-8",
        )
        (out_dir / "audit_execution_status.json").write_text(
            json.dumps({"status": "completed", "complete": True, "exit_code": 0}),
            encoding="utf-8",
        )
        (out_dir / "audit_resource_metrics.json").write_text(
            json.dumps({"complete": True, "stages": []}), encoding="utf-8"
        )
        (out_dir / "artifact_coverage.json").write_text(
            '{"complete":true}', encoding="utf-8"
        )
        for name in (
            "behavioral_report.json",
            "audit_qualidade_partida.md",
            "audit_qualidade_partida.html",
            "audit_economia.md",
            "audit_action_evaluator_por_decisao.md",
        ):
            (markdown_dir / name).write_text(f"generated:{name}", encoding="utf-8")
        return SimpleNamespace(returncode=0, stdout="done", stderr="")

    def test_generates_complete_bundle_and_hash_index_before_returning(self):
        with patch("viewer.audit_pipeline.subprocess.run", side_effect=self._fake_auditor) as run:
            result = generate_complete_audit(self.session)

        command = run.call_args.args[0]
        markdown_dir = Path(command[command.index("--markdown-dir") + 1])
        self.assertEqual(markdown_dir.name, "audit")
        self.assertEqual(markdown_dir.parent.parent, self.session)
        audit_dir = self.session / "audit"
        self.assertTrue((audit_dir / "audit_report.json").is_file())
        self.assertTrue((audit_dir / "audit_qualidade_partida.md").is_file())
        self.assertTrue((audit_dir / "audit_qualidade_partida.html").is_file())
        bundle = json.loads((audit_dir / "audit_bundle_manifest.json").read_text(encoding="utf-8"))
        indexed = {item["path"]: item for item in bundle["files"]}
        self.assertIn("audit_report.json", indexed)
        self.assertIn("audit_economia.md", indexed)
        self.assertNotIn("audit_bundle_manifest.json", indexed)
        self.assertEqual(result["file_count"], len(bundle["files"]))
        self.assertEqual(result["execution_status"]["status"], "completed")
        trace = json.loads(Path(result["diagnostics"]).read_text(encoding="utf-8"))
        self.assertEqual(trace["status"], "completed")
        self.assertEqual(trace["phase"], "atomic_publish_local")

    def test_incomplete_report_preserves_reason_and_partial_evidence(self):
        def incomplete_auditor(command, **_kwargs):
            out_dir = Path(command[command.index("--out-dir") + 1])
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "audit_report.json").write_text(
                json.dumps({
                    "execution_status": {
                        "status": "incomplete", "complete": False,
                        "error": "ValueError: broken stage",
                    }
                }),
                encoding="utf-8",
            )
            (out_dir / "audit_execution_status.json").write_text(
                json.dumps({
                    "status": "incomplete", "complete": False,
                    "error": "ValueError: broken stage",
                }),
                encoding="utf-8",
            )
            (out_dir / "audit_resource_metrics.json").write_text(
                json.dumps({
                    "complete": False,
                    "stages": [{
                        "name": "integrated_correlation",
                        "status": "failed",
                        "progress_records": 17,
                        "error": "ValueError: broken stage",
                    }],
                }),
                encoding="utf-8",
            )
            return SimpleNamespace(
                returncode=1, stdout="audit started",
                stderr="Traceback: ValueError: broken stage",
            )

        with patch("viewer.audit_pipeline.subprocess.run", side_effect=incomplete_auditor):
            with self.assertRaisesRegex(RuntimeError, "Processo auditor terminou com código 1"):
                generate_complete_audit(self.session)

        latest = json.loads(
            (self.session / "audit_generation_diagnostics" / "latest.json").read_text(encoding="utf-8")
        )
        trace_path = self.session / "audit_generation_diagnostics" / latest["trace"]
        trace = json.loads(trace_path.read_text(encoding="utf-8"))
        self.assertEqual(trace["status"], "failed")
        self.assertEqual(trace["phase"], "validate_subprocess")
        self.assertEqual(trace["evidence"]["partial_report"]["path"], "evidence/audit_report.partial.json")
        self.assertEqual(trace["evidence"]["resource_metrics"]["path"], "evidence/audit_resource_metrics.json")
        stderr_path = trace_path.parent / trace["evidence"]["stderr"]["path"]
        self.assertIn("ValueError: broken stage", stderr_path.read_text(encoding="utf-8"))
        metrics = json.loads(
            (trace_path.parent / "evidence" / "audit_resource_metrics.json").read_text(encoding="utf-8")
        )
        self.assertEqual(metrics["stages"][0]["progress_records"], 17)
        self.assertFalse((self.session / "audit" / "audit_bundle_manifest.json").exists())

    def test_blocks_bundle_when_report_does_not_confirm_complete_audit(self):
        def incomplete_auditor(command, **_kwargs):
            out_dir = Path(command[command.index("--out-dir") + 1])
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "audit_report.json").write_text(
                json.dumps({"execution_status": {"status": "running", "complete": False}}),
                encoding="utf-8",
            )
            return SimpleNamespace(returncode=0, stdout="", stderr="")

        with patch("viewer.audit_pipeline.subprocess.run", side_effect=incomplete_auditor):
            with self.assertRaisesRegex(RuntimeError, "não confirmou conclusão integral"):
                generate_complete_audit(self.session)
        self.assertFalse((self.session / "audit" / "audit_bundle_manifest.json").exists())


if __name__ == "__main__":
    unittest.main()
