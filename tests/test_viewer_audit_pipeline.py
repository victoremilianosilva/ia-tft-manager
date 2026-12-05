from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from viewer.audit_pipeline import (
    _GenerationTrace,
    _run_audit_subprocess,
    export_existing_context_markdown,
    generate_complete_audit,
)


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
            "audit_contexto_compacto_index.md",
            "audit_contexto_player_1.md",
            "audit_qualidade_partida.md",
            "audit_economia.md",
            "audit_action_evaluator_por_decisao.md",
        ):
            (markdown_dir / name).write_text(f"generated:{name}", encoding="utf-8")
        return SimpleNamespace(returncode=0, stdout="done", stderr="")

    def test_generates_compact_local_bundle_without_json_or_content_hashes(self):
        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=self._fake_auditor) as run:
            result = generate_complete_audit(self.session)

        command = run.call_args.args[0]
        markdown_dir = Path(command[command.index("--markdown-dir") + 1])
        self.assertEqual(markdown_dir.name, "audit")
        self.assertEqual(markdown_dir.parent.parent, self.session)
        audit_dir = self.session / "audit"
        self.assertFalse((audit_dir / "audit_report.json").exists())
        self.assertTrue((audit_dir / "audit_qualidade_partida.md").is_file())
        self.assertTrue((audit_dir / "audit_contexto_compacto_index.md").is_file())
        self.assertTrue(Path(result["report_path"]).is_file())
        self.assertEqual(Path(result["report_path"]).parent.name, ".audit_internal")
        bundle = json.loads((audit_dir / "audit_bundle_manifest.json").read_text(encoding="utf-8"))
        indexed = {item["path"]: item for item in bundle["files"]}
        self.assertIn("audit_contexto_compacto_index.md", indexed)
        self.assertIn("audit_economia.md", indexed)
        self.assertNotIn("audit_report.json", indexed)
        self.assertNotIn("audit_bundle_manifest.json", indexed)
        self.assertTrue(all("sha256" not in item for item in bundle["files"]))
        self.assertTrue(all("modified_ns" in item for item in bundle["files"]))
        self.assertEqual(result["file_count"], len(bundle["files"]))
        self.assertEqual(result["execution_status"]["status"], "completed")

        # Re-exporting from the existing report must not run the 30-minute audit again.
        compact = export_existing_context_markdown(self.session)
        self.assertEqual(run.call_count, 1)
        self.assertGreaterEqual(compact["file_count"], 1)
        self.assertTrue((audit_dir / "audit_contexto_compacto_index.md").is_file())

        trace = json.loads(Path(result["diagnostics"]).read_text(encoding="utf-8"))
        self.assertEqual(trace["status"], "completed")
        self.assertEqual(trace["phase"], "atomic_publish_local")

    def test_existing_legacy_report_exports_markdown_without_rerun_and_moves_large_files(self):
        audit_dir = self.session / "audit"
        audit_dir.mkdir()
        report = {
            "execution_status": {"status": "completed", "complete": True, "exit_code": 0},
            "decision_timeline": [],
            "end_to_end_decision_trace": {"records": []},
            "round_outcome_timeline": [],
        }
        (audit_dir / "audit_report.json").write_text(json.dumps(report), encoding="utf-8")
        (audit_dir / "legacy.html").write_text("<html>old</html>", encoding="utf-8")
        (audit_dir / "existing.md").write_text("# Existing report", encoding="utf-8")

        with patch("viewer.audit_pipeline._run_audit_subprocess") as run:
            result = export_existing_context_markdown(self.session)

        run.assert_not_called()
        self.assertTrue(Path(result["report_path"]).is_file())
        self.assertFalse((audit_dir / "audit_report.json").exists())
        self.assertFalse((audit_dir / "legacy.html").exists())
        self.assertTrue((self.session / ".audit_internal" / "audit_report.json").is_file())
        self.assertTrue((self.session / ".audit_internal" / "legacy_artifacts" / "legacy.html").is_file())
        self.assertTrue((audit_dir / "audit_contexto_compacto_index.md").is_file())
        self.assertTrue((audit_dir / "existing.md").is_file())
        self.assertTrue(all(
            path.suffix == ".md" or path.name == "audit_bundle_manifest.json"
            for path in audit_dir.iterdir()
        ))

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

        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=incomplete_auditor):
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


    def test_subprocess_reports_live_stage_progress_from_resource_telemetry(self):
        import time

        telemetry_path = self.session / "audit_resource_metrics.json"
        trace = _GenerationTrace(self.session)
        messages = []

        class FakeProcess:
            returncode = 0

            def communicate(self):
                telemetry_path.write_text(json.dumps({
                    "complete": False,
                    "stages": [{
                        "name": "integrated_correlation",
                        "status": "running",
                        "progress_records": 23,
                        "input_file_count": 4,
                        "input_bytes": 4096,
                    }],
                }), encoding="utf-8")
                time.sleep(0.7)
                telemetry_path.write_text(json.dumps({
                    "complete": True,
                    "stages": [{
                        "name": "integrated_correlation",
                        "status": "completed",
                        "progress_records": 23,
                        "duration_seconds": 0.7,
                    }],
                }), encoding="utf-8")
                return "stdout", "stderr"

        with patch("viewer.audit_pipeline.subprocess.Popen", return_value=FakeProcess()):
            result = _run_audit_subprocess(
                ["python", "audit.py"],
                cwd=self.session,
                telemetry_path=telemetry_path,
                trace=trace,
                notify=messages.append,
            )

        self.assertEqual(result.returncode, 0)
        self.assertTrue(any("integrated_correlation" in message for message in messages))
        trace_data = json.loads((trace.root / "generation_trace.json").read_text(encoding="utf-8"))
        self.assertTrue(any(
            event["status"] == "progress"
            and event.get("details", {}).get("current_stage") == "integrated_correlation"
            for event in trace_data["events"]
        ))

    def test_blocks_bundle_when_report_does_not_confirm_complete_audit(self):
        def incomplete_auditor(command, **_kwargs):
            out_dir = Path(command[command.index("--out-dir") + 1])
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "audit_report.json").write_text(
                json.dumps({"execution_status": {"status": "running", "complete": False}}),
                encoding="utf-8",
            )
            return SimpleNamespace(returncode=0, stdout="", stderr="")

        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=incomplete_auditor):
            with self.assertRaisesRegex(RuntimeError, "não confirmou conclusão integral"):
                generate_complete_audit(self.session)
        self.assertFalse((self.session / "audit" / "audit_bundle_manifest.json").exists())


if __name__ == "__main__":
    unittest.main()
