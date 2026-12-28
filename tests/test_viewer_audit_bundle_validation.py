from __future__ import annotations

import hashlib
import tempfile
import unittest
import sys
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

    def test_generation_writes_a_valid_canonical_manifest(self):
        from scripts.audit_viewer_match import finalize_markdown_documents

        report = "# Report\\n\\nBody\\n"
        written = finalize_markdown_documents(self.root, {"report.md": report})

        self.assertIn("audit_bundle_manifest.md", written)
        result = validate_bundle(self.root)
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["checked_files"], 1)
        manifest = (self.root / "audit_bundle_manifest.md").read_text(encoding="utf-8")
        self.assertIn("| report.md |", manifest)


    def test_later_persistence_stage_preserves_reports_and_refreshes_manifest(self):
        from scripts.audit_viewer_match import finalize_markdown_documents

        finalize_markdown_documents(self.root, {
            "audit_qualidade_partida.md": "# Quality index\n",
            "audit_qualidade_partida_capitulo_001.md": "# Composition Intelligence\n",
        })
        finalize_markdown_documents(
            self.root, {"audit_performance.md": "# Performance\n"}, prune_stale=False
        )

        result = validate_bundle(self.root)
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["checked_files"], 3)
        self.assertTrue((self.root / "audit_qualidade_partida.md").is_file())
        self.assertTrue((self.root / "audit_qualidade_partida_capitulo_001.md").is_file())
        manifest = (self.root / "audit_bundle_manifest.md").read_text(encoding="utf-8")
        self.assertIn("| audit_performance.md |", manifest)
        self.assertIn("| audit_qualidade_partida.md |", manifest)

    def test_manifest_is_portable_between_lf_and_crlf_checkouts(self):
        report = self.root / "report.md"
        report.write_bytes(b"# Header\r\n\r\nBody\r\n")
        self._manifest(report, b"# Header\n\nBody\n")
        size, digest = canonical_markdown_digest(report)
        self.assertEqual(size, len(b"# Header\n\nBody\n"))
        self.assertEqual(digest, hashlib.sha256(b"# Header\n\nBody\n").hexdigest())
        self.assertTrue(validate_bundle(self.root)["ok"])

    def test_historical_generation_trace_provides_total_and_stage_baseline(self):
        from scripts.validate_viewer_audit_bundle import (
            compare_with_generation_trace,
            parse_generation_trace,
        )

        trace = self.root / "generation_trace.md"
        trace.write_text(
            "# Diagnóstico\n"
            "- Duração: 976.286 s\n"
            "| Etapa concluída: integrated_correlation |\n"
            "\n"
            "  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 200.715588}\n",
            encoding="utf-8",
        )
        baseline = parse_generation_trace(trace)
        comparison = compare_with_generation_trace(
            {
                "duration_seconds": 900.0,
                "stages": [{"name": "integrated_correlation", "duration_seconds": 180.0}],
            },
            baseline,
        )

        assert baseline["duration_seconds"] == 976.286
        assert baseline["stages"][0]["name"] == "integrated_correlation"
        assert comparison["total_duration"]["delta_percent"] < 0
        assert comparison["stage_durations"]["integrated_correlation"]["delta_percent"] < 0
        assert comparison["memory_comparison"] == "unavailable_in_historical_generation_trace"

    def test_reports_broken_relative_markdown_links(self):
        report = self.root / "report.md"
        report.write_text("# Report\n\n[missing](does-not-exist.md)\n", encoding="utf-8")
        canonical = report.read_bytes()
        self._manifest(report, canonical)
        result = validate_bundle(self.root)
        self.assertFalse(result["ok"])
        self.assertTrue(any("broken internal link" in error for error in result["errors"]))


    def test_benchmark_resolves_generic_python_to_active_interpreter(self):
        from scripts.validate_viewer_audit_bundle import benchmark

        result = benchmark(
            ["python", "-c", "import sys; print(sys.executable)"],
            cwd=self.root,
            output_dir=self.root,
        )

        assert result["exit_code"] == 0
        assert result["command"][0] == sys.executable
        assert sys.executable in result["stdout_tail"]

    def test_benchmark_bounds_captured_output_and_reports_stage_throughput(self):
        from scripts.validate_viewer_audit_bundle import benchmark

        telemetry = self.root / "audit_resource_metrics.json"
        telemetry.write_text(
            '{"complete":true,"observed_process_peak_rss_bytes":1234,"stages":['
            '{"name":"parse","status":"completed","duration_seconds":2.0,'
            '"records_processed":20,"input_file_count":1,"input_bytes":200}]}',
            encoding="utf-8",
        )
        result = benchmark(
            [sys.executable, "-c", "print('x' * 12000)"],
            cwd=self.root,
            output_dir=self.root,
        )

        assert result["exit_code"] == 0
        assert len(result["stdout_tail"]) <= 4000
        assert result["telemetry_complete"] is True
        assert result["telemetry_peak_rss_bytes"] == 1234
        assert result["stages"][0]["records_per_second"] == 10.0
        assert result["output_file_count"] >= 1

    def test_reports_markdown_files_missing_from_manifest(self):
        report = self.root / "report.md"
        report.write_text("# Report\n", encoding="utf-8")
        self._manifest(report, report.read_bytes())
        extra = self.root / "extra.md"
        extra.write_text("# Extra\n", encoding="utf-8")

        result = validate_bundle(self.root)

        self.assertFalse(result["ok"])
        self.assertTrue(any("unmanifested Markdown file: extra.md" in error for error in result["errors"]))

    def test_rejects_non_markdown_artifacts_inside_bundle(self):
        report = self.root / "report.md"
        report.write_text("# Report\n", encoding="utf-8")
        self._manifest(report, report.read_bytes())
        (self.root / "unexpected.json").write_text("{}", encoding="utf-8")

        result = validate_bundle(self.root)

        self.assertFalse(result["ok"])
        self.assertTrue(any("non-Markdown file in audit bundle" in error for error in result["errors"]))

    def test_rejects_manifest_entry_that_escapes_bundle(self):
        outside = self.root.parent / "outside-manifest.md"
        outside.write_text("# Outside\n", encoding="utf-8")
        try:
            digest = hashlib.sha256(outside.read_bytes()).hexdigest()
            self.root.joinpath("audit_bundle_manifest.md").write_text(
                "# Manifest\n\n| Arquivo | Bytes | SHA-256 | Modificado (ns) |\n"
                "|---|---:|---|---:|\n"
                f"| ../{outside.name} | {outside.stat().st_size} | {digest} | 123 |\n",
                encoding="utf-8",
            )
            result = validate_bundle(self.root)
            self.assertFalse(result["ok"])
            self.assertTrue(any("manifest path escapes audit bundle" in error for error in result["errors"]))
        finally:
            outside.unlink(missing_ok=True)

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


    def test_raw_viewer_session_artifacts_are_ignored_but_markdown_remains_publishable(self):
        ignore = (Path(__file__).resolve().parents[1] / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("viewer/sessions/**/*.tft", ignore)
        self.assertIn("viewer/sessions/**/audit_exports/*.jsonl", ignore)
        self.assertNotIn("!viewer/sessions/**/*.jsonl", ignore)
        self.assertNotIn("!viewer/sessions/**/ppo_decision_logits.jsonl", ignore)

    def test_bundle_validator_rejects_raw_jsonl_and_tft_inside_publishable_bundle(self):
        report = self.root / "report.md"
        report.write_text("# Report\\n", encoding="utf-8")
        self._manifest(report, report.read_bytes())
        (self.root / "raw.jsonl").write_text('{"logits":[]}\\n', encoding="utf-8")
        (self.root / "player_1_log.tft").write_text("raw session log", encoding="utf-8")
        result = validate_bundle(self.root)
        self.assertFalse(result["ok"])
        self.assertTrue(any("non-Markdown file in audit bundle" in error for error in result["errors"]))


if __name__ == "__main__":
    unittest.main()
