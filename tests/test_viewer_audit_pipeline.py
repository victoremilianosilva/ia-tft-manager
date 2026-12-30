from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from viewer.audit_pipeline import (
    _GenerationTrace,
    _run_audit_subprocess,
    _execution_failure_reason,
    export_existing_context_markdown,
    generate_complete_audit,
)


class CompleteAuditPipelineTests(unittest.TestCase):
    def test_audit_window_uses_structured_report_not_removed_quality_markdown(self):
        source = (
            Path(__file__).resolve().parents[1] / "viewer" / "audit_window.py"
        ).read_text(encoding="utf-8")
        self.assertNotIn("audit_qualidade_partida.md", source)
        self.assertIn('self.report = audit_result["report"]', source)
        self.assertIn("self._render_report()", source)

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
            "audit_economia.md",
            "audit_action_evaluator_por_decisao.md",
        ):
            (markdown_dir / name).write_text(f"generated:{name}", encoding="utf-8")
        return SimpleNamespace(returncode=0, stdout="done", stderr="")

    def test_generates_compact_local_bundle_with_per_file_sha256(self):
        player_log = self.session / "player_1_log.json"
        player_log.write_text('{"player":1,"events":[]}', encoding="utf-8")
        legacy_cache = self.session / ".audit_internal"
        legacy_cache.mkdir()
        (legacy_cache / "audit_report.json").write_text('{"legacy":true}', encoding="utf-8")
        legacy_diagnostics = self.session / "audit_generation_diagnostics" / "latest.json"
        legacy_diagnostics.parent.mkdir()
        legacy_diagnostics.write_text('{"legacy":true}', encoding="utf-8")
        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=self._fake_auditor) as run:
            result = generate_complete_audit(self.session)

        command = run.call_args.args[0]
        markdown_dir = Path(command[command.index("--markdown-dir") + 1])
        self.assertEqual(markdown_dir.name, "audit")
        self.assertEqual(markdown_dir.parent.parent, self.session)
        audit_dir = self.session / "audit"
        self.assertFalse((audit_dir / "audit_report.json").exists())
        self.assertFalse((audit_dir / "audit_qualidade_partida.md").exists())
        self.assertFalse(any(
            path.name.startswith("audit_qualidade_partida_capitulo_")
            for path in audit_dir.iterdir()
        ))
        self.assertTrue((audit_dir / "audit_contexto_compacto_index.md").is_file())
        self.assertIsNone(result["report_path"])
        self.assertIsInstance(result["report"], dict)
        self.assertEqual(result["report"]["execution_status"]["status"], "completed")
        self.assertFalse((self.session / ".audit_internal").exists())
        self.assertFalse(legacy_diagnostics.exists())
        self.assertEqual(player_log.read_text(encoding="utf-8"), '{"player":1,"events":[]}')
        remaining_json = {
            path.relative_to(self.session).as_posix()
            for path in self.session.rglob("*.json") if path.is_file()
        }
        self.assertEqual(remaining_json, {"metadata.json", "player_1_log.json"})
        bundle_md = (audit_dir / "audit_bundle_manifest.md").read_text(encoding="utf-8")
        self.assertIn("audit_contexto_compacto_index.md", bundle_md)
        self.assertIn("audit_economia.md", bundle_md)
        self.assertIn("SHA-256 por arquivo Markdown", bundle_md)
        self.assertIn("Versão do formato: 4", bundle_md)
        self.assertRegex(bundle_md, r"\| audit_contexto_compacto_index\.md \| \d+ \| [0-9a-f]{64} \|")
        self.assertEqual(result["file_count"], len([
            path for path in audit_dir.rglob("*") if path.is_file() and path.name != "audit_bundle_manifest.md"
        ]))
        exports_dir = self.session / "audit_exports"
        self.assertTrue((exports_dir / "ppo_export_status.md").is_file())
        self.assertTrue((exports_dir / "ppo_export_manifest.md").is_file())
        self.assertEqual(result["ppo_export"]["status"], "unavailable")
        self.assertIn("sqlite_missing", (exports_dir / "ppo_export_status.md").read_text(encoding="utf-8"))
        self.assertTrue(all(path.suffix == ".md" for path in audit_dir.rglob("*") if path.is_file()))
        for line in bundle_md.splitlines():
            if not line.startswith("| ") or line.startswith("| Arquivo") or line.startswith("|---"):
                continue
            columns = [column.strip() for column in line.strip("|").split("|")]
            if len(columns) == 4 and columns[2]:
                canonical = (audit_dir / columns[0]).read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
                assert hashlib.sha256(canonical).hexdigest() == columns[2]
        diagnostics_root = self.session / "audit_generation_diagnostics"
        self.assertTrue(all(
            path.suffix in {".md", ".log"}
            for path in diagnostics_root.rglob("*") if path.is_file()
        ))

        # Re-exporting from the existing report must not run the 30-minute audit again.
        compact = export_existing_context_markdown(self.session)
        self.assertEqual(run.call_count, 1)
        self.assertGreaterEqual(compact["file_count"], 1)
        self.assertTrue((audit_dir / "audit_contexto_compacto_index.md").is_file())

        trace = Path(result["diagnostics"]).read_text(encoding="utf-8")
        self.assertIn("**completed**", trace)
        self.assertIn("atomic_publish_local", trace)
        self.assertTrue(Path(result["diagnostics"]).name.endswith(".md"))

    def test_existing_legacy_report_exports_markdown_without_rerun_and_removes_audit_json(self):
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
        self.assertIsNone(result["report_path"])
        self.assertFalse((audit_dir / "audit_report.json").exists())
        self.assertFalse((audit_dir / "legacy.html").exists())
        self.assertFalse((self.session / ".audit_internal").exists())
        self.assertTrue((audit_dir / "audit_contexto_compacto_index.md").is_file())
        self.assertTrue((audit_dir / "existing.md").is_file())
        self.assertEqual(
            (self.session / "audit_exports" / "ppo_export_status.md").is_file(), True
        )
        self.assertTrue(all(path.suffix == ".md" for path in audit_dir.rglob("*") if path.is_file()))

    def test_exports_persisted_ppo_logits_and_manifest_without_csv(self):
        database = self.session / "viewer_session.sqlite3"
        database.write_bytes(b"sqlite-test-placeholder")

        def fake_export(session, out_dir, *, gold_min, critical_hp, expected_match_id=None):
            self.assertEqual(Path(session), database)
            self.assertEqual(gold_min, 50.0)
            self.assertEqual(critical_hp, 20.0)
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "ppo_decision_logits.jsonl").write_text(
                '{"action":{"logits":[0.1,0.2]},"strategy":{"selected_name":"PRESERVE_WIN_STREAK"}}\\n',
                encoding="utf-8",
            )
            (out_dir / "ppo_decision_logits.csv").write_text("temporary,csv\\n", encoding="utf-8")
            (out_dir / "ppo_decision_logits.md").write_text(
                "# PPO coverage\\n\\n- decisions: 1\\n", encoding="utf-8"
            )
            return {"match_id": "audit-pipeline-test", "decisions": 1, "filtered": 1}

        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=self._fake_auditor):
            with patch("scripts.export_ppo_decision_logits.export", side_effect=fake_export):
                result = generate_complete_audit(self.session)

        exports_dir = self.session / "audit_exports"
        self.assertEqual(result["ppo_export"]["status"], "completed")
        self.assertTrue((exports_dir / "ppo_decision_logits.jsonl").is_file())
        self.assertTrue((exports_dir / "ppo_decision_logits.md").is_file())
        self.assertFalse((exports_dir / "ppo_decision_logits.csv").exists())
        manifest = (exports_dir / "ppo_export_manifest.md").read_text(encoding="utf-8")
        self.assertIn("ppo_decision_logits.jsonl", manifest)
        self.assertIn("Evidências PPO brutas versionáveis", manifest)
        self.assertIn("SHA-256", manifest)
        self.assertTrue((self.session / "audit" / "audit_bundle_manifest.md").is_file())

    def test_ppo_export_failure_preserves_previous_audit_and_export_packages(self):
        (self.session / "viewer_session.sqlite3").write_bytes(b"sqlite-test-placeholder")
        old_audit = self.session / "audit"
        old_audit.mkdir()
        (old_audit / "previous.md").write_text("# previous audit", encoding="utf-8")
        old_exports = self.session / "audit_exports"
        old_exports.mkdir()
        (old_exports / "previous.md").write_text("# previous export", encoding="utf-8")

        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=self._fake_auditor):
            with patch(
                "scripts.export_ppo_decision_logits.export",
                side_effect=ValueError("invalid completed SQLite session"),
            ):
                with self.assertRaisesRegex(RuntimeError, "invalid completed SQLite session"):
                    generate_complete_audit(self.session)

        self.assertEqual((old_audit / "previous.md").read_text(encoding="utf-8"), "# previous audit")
        self.assertEqual((old_exports / "previous.md").read_text(encoding="utf-8"), "# previous export")
        self.assertFalse((old_audit / "audit_bundle_manifest.md").exists())

    def test_incomplete_report_preserves_reason_and_partial_evidence(self):
        def incomplete_auditor(command, **_kwargs):
            out_dir = Path(command[command.index("--out-dir") + 1])
            out_dir.mkdir(parents=True, exist_ok=True)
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

        latest = (self.session / "audit_generation_diagnostics" / "latest.md").read_text(encoding="utf-8")
        self.assertIn("**failed**", latest)
        self.assertIn("generation_trace.md", latest)
        trace_path = next((self.session / "audit_generation_diagnostics").rglob("generation_trace.md"))
        trace = trace_path.read_text(encoding="utf-8")
        self.assertIn("validate_subprocess", trace)
        self.assertIn("execution_status.md", trace)
        self.assertIn("resource_metrics.md", trace)
        stderr_path = trace_path.parent / "evidence" / "stderr.md"
        self.assertIn("ValueError: broken stage", stderr_path.read_text(encoding="utf-8"))
        metrics = (trace_path.parent / "evidence" / "resource_metrics.md").read_text(encoding="utf-8")
        self.assertIn("integrated_correlation", metrics)
        self.assertIn("17", metrics)
        self.assertFalse((self.session / "audit" / "audit_bundle_manifest.md").exists())


    def test_process_evidence_preserves_complete_output_and_metadata(self):
        from viewer.audit_pipeline import _CAPTURE_LIMIT

        trace = _GenerationTrace(self.session)
        complete_stderr = "begin-" + ("diagnostic-" * (_CAPTURE_LIMIT // 8)) + "-end"
        trace.attach_process_evidence(
            stdout="",
            stderr=complete_stderr,
            status_source=None,
            telemetry_source=None,
            process_metadata={
                "pid": 123,
                "returncode": 1,
                "duration_seconds": 12.5,
                "stdout_chars": 0,
                "stderr_chars": len(complete_stderr),
                "working_directory": str(self.session),
                "command": ["python", "audit.py"],
            },
        )

        stderr_path = trace.root / "evidence" / "stderr.md"
        process_path = trace.root / "evidence" / "process.md"
        captured = stderr_path.read_text(encoding="utf-8")
        self.assertIn("begin-", captured)
        self.assertIn("-end", captured)
        self.assertEqual(captured.count("diagnostic-"), complete_stderr.count("diagnostic-"))
        self.assertIn("pid: 123", process_path.read_text(encoding="utf-8"))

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
        self.assertEqual(result.metadata["returncode"], 0)
        self.assertEqual(result.metadata["stdout_chars"], len("stdout"))
        self.assertEqual(result.metadata["stderr_chars"], len("stderr"))
        self.assertGreaterEqual(result.metadata["duration_seconds"], 0)
        self.assertTrue(any("integrated_correlation" in message for message in messages))
        trace_data = (trace.root / "generation_trace.md").read_text(encoding="utf-8")
        self.assertIn("Etapa de auditoria em execução: integrated_correlation", trace_data)

    def test_blocks_bundle_when_status_does_not_confirm_complete_audit(self):
        def incomplete_auditor(command, **_kwargs):
            out_dir = Path(command[command.index("--out-dir") + 1])
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "audit_execution_status.json").write_text(
                json.dumps({"status": "running", "complete": False}), encoding="utf-8"
            )
            return SimpleNamespace(returncode=0, stdout="", stderr="")

        with patch("viewer.audit_pipeline._run_audit_subprocess", side_effect=incomplete_auditor):
            with self.assertRaisesRegex(RuntimeError, "não confirmou conclusão integral"):
                generate_complete_audit(self.session)
        self.assertFalse((self.session / "audit" / "audit_bundle_manifest.md").exists())


def test_execution_envelope_metrics_fallback_survives_locked_telemetry_sidecar():
    status = {
        "status": "completed",
        "complete": True,
        "resource_metrics": {
            "complete": True,
            "stages": [{"name": "markdown_persistence", "status": "completed"}],
        },
    }

    assert _execution_failure_reason(
        returncode=0,
        execution_status=status,
        telemetry=None,
    ) == "Auditoria não confirmou conclusão integral."


def test_execution_envelope_fallback_never_hides_failed_audit_stage():
    status = {
        "status": "completed",
        "complete": True,
        "resource_metrics": {
            "complete": True,
            "stages": [{"name": "markdown_persistence", "status": "completed"}],
        },
    }
    stale_telemetry = {
        "complete": False,
        "stages": [{"name": "artifact_coverage", "status": "failed", "error": "broken"}],
    }

    assert "artifact_coverage (failed)" in _execution_failure_reason(
        returncode=0,
        execution_status=status,
        telemetry=stale_telemetry,
    )


def test_execution_envelope_fallback_recovers_stale_running_telemetry():
    status = {
        "status": "completed",
        "complete": True,
        "resource_metrics": {
            "complete": True,
            "stages": [{"name": "temporary_store_cleanup", "status": "completed"}],
        },
    }
    stale_telemetry = {
        "complete": False,
        "stages": [{"name": "temporary_store_cleanup", "status": "running"}],
    }

    assert _execution_failure_reason(
        returncode=0,
        execution_status=status,
        telemetry=stale_telemetry,
    ) == "Auditoria não confirmou conclusão integral."


if __name__ == "__main__":
    unittest.main()
