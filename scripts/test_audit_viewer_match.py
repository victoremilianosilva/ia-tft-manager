import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts import audit_viewer_match as audit
from viewer.player_logs import PlayerJsonLogWriter, _mask_audit
from viewer.audit_report_io import load_audit_report
from viewer.sqlite_store import ViewerSQLiteStore
from viewer.coverage_audit import build_sqlite_session_coverage_audit, format_sqlite_session_coverage_markdown



def unit(name, **extra):
    return {"champion_id": name, "occupied": True, **extra}


class UnifiedAuditRegressionTests(unittest.TestCase):
    def test_structured_json_inside_tft_extension_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            doc = {"entries": [{"event_type": "match_started", "payload": {"state": {"board": [], "bench": []}}}]}
            path = root / "player_1_log.tft"
            path.write_text(json.dumps(doc), encoding="utf-8")
            parsed = audit.read_json(path)
            self.assertIsInstance(parsed, dict)
            self.assertEqual(len(parsed["entries"]), 1)

    def test_session_audit_uses_sqlite_player_events_without_json_sidecars(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            store = ViewerSQLiteStore(root / "viewer_session.sqlite3", match_id="sqlite-player-events")
            store.set_metadata({"termination_status": "completed", "finished": True})
            store.append_player_events([{
                "schema_version": 1, "match_id": "sqlite-player-events",
                "player_id": 0, "player_number": 1, "sequence_id": 1,
                "step": 0, "round": 1, "stage": 1, "round_in_stage": 1,
                "event_type": "match_started", "timestamp": "10:00:00",
                "timestamp_iso": "2026-12-10T10:00:00+00:00", "tag": "round_msg",
                "text": "--- INÍCIO DA PARTIDA ---",
                "payload": {"state": {"board": [], "bench": []}},
            }])
            store.close()
            text_log = root / "player_1_log.tft"
            text_log.write_text("", encoding="utf-8")
            report = {
                "issues": [], "players_seen": set(), "log_files": [],
                "purchase_sequence_metrics": {}, "economic_action_metrics": {},
                "composition_direction_metrics": {}, "strategic_planner_metrics": {},
                "board_quality_metrics": {}, "team_progression_metrics": {},
                "decision_audit_metrics": {}, "decision_timeline": [],
                "round_outcome_timeline": [], "entries_read": 0,
                "diagnostics_missing": 0, "notes": [], "mask_note_added": False,
            }

            audit.audit_session_inputs([text_log], [], report, 20, 10)

            self.assertEqual(report["entries_read"], 1)
            self.assertIn("1", report["players_seen"])
            self.assertEqual(
                report["elimination_filter"]["Jogador 1"]["entries_total"], 1
            )
            self.assertFalse(any("sidecar estruturado inválido" in note for note in report["notes"]))

            for metrics in report.get("text_log_metrics", {}).values():
                timeline = metrics.get("timeline")
                if callable(getattr(timeline, "close", None)):
                    timeline.close()

    def test_nested_board_supported(self):
        state = {"board": [[unit("A"), None], [None, unit("B")]], "bench": []}
        self.assertEqual([audit.unit_name(u) for _, _, u in audit.iter_units(state)], ["A", "B"])

    def test_legacy_text_log_reconstructs_strategy_action_and_gold(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "player_1_log.tft"
            path.write_text(
                "[10:00:00] REROLL LOJA | Rew: -0.04\n"
                "    STRATEGY: FAST8 | COMP DIRECTION: Invoker | FOCUS: Support\n"
                "    STRATEGY REASON: FAST8 target | CONF: 0.90\n"
                "    GOLD: 34 | renda base +5 | juros +3 | sequência +0 | vitória +0\n",
                encoding="utf-8",
            )
            report = {"issues": [], "players_seen": set(), "log_files": []}
            audit.audit_text(path, report)
            metrics = report["text_log_metrics"]["Jogador 1"]
            self.assertEqual(metrics["action_counts"]["REROLL"], 1)
            self.assertEqual(metrics["timeline"][0]["strategy"], "FAST8")
            self.assertEqual(metrics["timeline"][0]["gold_after"], 34)
            self.assertEqual(metrics["timeline"][0]["income"]["interest"], 3)
            self.assertEqual(metrics["timeline"][0]["conformity_candidate"], "FAST8_REROLL_REVIEW")

    def test_mask_audit_preserves_legal_alternatives(self):
        mask = {"type_mask": [1, 1, 1, 0, 0, 1, 1, 0, 0], "shop_mask": [1, 0, 1, 0, 0],
                "bench_source_mask": [1] + [0] * 8, "board_target_mask": [0] * 28,
                "board_source_mask": [0] * 28, "bench_to_board_target_masks": [[0] * 28 for _ in range(9)],
                "board_move_target_masks": [[0] * 28 for _ in range(28)]}
        result = _mask_audit([0, 2, 0, 0, 0, 0], mask)
        self.assertTrue(result["chosen_type_enabled"])
        self.assertTrue(result["chosen_action_fully_validated"])
        self.assertEqual(result["legal_shop_slots"], [0, 2])
        self.assertIn({"id": 1, "name": "REROLL"}, result["legal_action_types"])

    def test_writer_persists_structured_events_in_sqlite(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            store = ViewerSQLiteStore(root / "viewer_session.sqlite3", match_id="test-match")
            writer = PlayerJsonLogWriter(root, match_id="test-match", checkpoint_sha256="abc",
                seed=7, deterministic=True, catalog_path=root / "missing-catalog.json",
                sqlite_store=store)
            writer.close()
            store.close()
            with sqlite3.connect(root / "viewer_session.sqlite3") as connection:
                metadata = dict(connection.execute(
                    "SELECT key, value_json FROM session_metadata"
                ).fetchall())
                events = [
                    json.loads(row[0]) for row in connection.execute(
                        "SELECT payload_json FROM player_events WHERE player_id = 0"
                    )
                ]
            self.assertEqual(json.loads(metadata["schema_version"]), 1)
            self.assertEqual(json.loads(metadata["match_id"]), "test-match")
            self.assertEqual(len(events), 1)
            self.assertFalse((root / "player_1_log.json").exists())
            self.assertTrue((root / "player_1_log.tft").is_file())
            snapshot = writer._player_snapshot(
                {"positioning_score": 0.7, "board_quality_score": 0.7,
                 "board_positional_score": 0.4, "board_structural_score": 0.3,
                 "board_frontline_count": 2},
                {"board_quality_score": 0.0, "board_positional_score": 0.0,
                 "board_structural_score": 0.0, "board_frontline_count": 0},
            )
            self.assertEqual(snapshot["positioning_score"], 0.7)
            self.assertEqual(snapshot["board_quality_score"], 0.7)
            self.assertEqual(snapshot["board_positional_score"], 0.4)
            self.assertEqual(snapshot["board_structural_score"], 0.3)
            self.assertEqual(snapshot["board_frontline_count"], 2)

    def test_decision_audit_crosses_mask_reward_and_uuid(self):
        entry = {"event_type": "action", "sequence_id": 1, "step": 10, "round": 4, "payload": {
            "action": [0, 0, 0, 0, 0, 0], "action_name": "BUY",
            "decision_context": {"hp": 72, "level": 5, "gold": 22, "xp": 4, "board_power": 40, "strategy": "STABILIZE"},
            "legal_action_audit": {"chosen_type_enabled": True, "chosen_action_fully_validated": True,
                                   "legal_action_types": [{"id": 0, "name": "BUY"}]},
            "action_mask_before": {"type_mask": [1]},
            "reward_components": {"action": 0.1, "combat": 0.0, "placement": 0.0, "returned_reward": 0.1},
            "state_before": {"board": [], "bench": []},
            "state_after": {"board": [], "bench": [unit("A", uuid="unit-uuid")]}}}
        report = {"issues": []}
        audit.audit_decision_context([entry], "Jogador 1", report)
        metrics = report["decision_audit_metrics"]["Jogador 1"]
        self.assertEqual(metrics["mask_snapshots"], 1)
        self.assertEqual(metrics["reward_channels_complete"], 1)
        self.assertEqual(report["decision_timeline"][0]["unit_changes"]["added"][0]["uuid"], "unit-uuid")

    def test_uuid_signature_distinguishes_duplicate_champions(self):
        state = {"board": [], "bench": [unit("A", uuid="unit-1"), unit("A", uuid="unit-2")]}
        sig = audit.signature(state)
        self.assertEqual(len(sig), 2)
        self.assertNotEqual(sig[0][2], sig[1][2])


    def test_full_report_includes_decision_evidence_and_existing_summary(self):
        report = {
            "source": "fixture", "log_files": ["player_1_log.json"],
            "players_seen": ["1"], "entries_read": 1, "diagnostics_missing": 0,
            "issues": [{"severity": "MEDIUM", "code": "TEST", "player": "Jogador 1",
                        "round": "2-1", "step": 7, "message": "review", "evidence": {"gold": 12}}],
            "notes": [],
            "decision_timeline": [{
                "player": "Jogador 1", "round": "2-1", "step": 7, "sequence_id": 8,
                "action": [0, 1, 0, 0, 0, 0], "action_name": "BUY", "strategy": "STABILIZE",
                "decision_context": {"gold": 12, "level": 4},
                "state_before": {"gold": 12, "board": [unit("A", uuid="u1")]},
                "state_after": {"gold": 9, "board": [unit("A", uuid="u1")], "comp_direction": "A"},
                "legal_action_audit": {"chosen_type_enabled": True, "raw_mask": {"type_mask": [1, 1]}},
                "action_mask_before": {"type_mask": [1, 1]},
                "policy_diagnostics": {"entropy": 0.2},
                "reward_components": {"action": 0.25},
                "economic_diagnostics": {"action_cost": 3},
                "unit_changes": {"added": [], "removed": []},
                "composition_diagnostics": {"unit_fit": {"focus_fit_score": 1.0}},
                "item_audit": {"inventory_after": ["item_a"]},
            }],
        }
        full = audit.markdown_full_report(report)
        self.assertTrue(full.startswith("# Auditoria da partida TFT"))
        self.assertIn("## Evidências resumidas dos achados", full)
        self.assertIn("Legalidade: tipo permitido", full)
        self.assertNotIn('"type_mask": [', full)
        self.assertNotIn('"focus_fit_score": 1.0', full)
        self.assertNotIn('"inventory_after": [', full)
        self.assertIn("Evidência adicional: gold=12", full)

    def test_full_report_supports_legacy_without_decisions(self):
        full = audit.markdown_full_report({
            "source": "legacy", "log_files": [], "players_seen": [],
            "entries_read": 0, "diagnostics_missing": 0, "issues": [],
            "notes": [], "decision_timeline": [],
        })
        self.assertIn("Decisões únicas estruturadas: 0", full)



    def test_unified_audit_generates_hold_baseline_report(self):
        actions = """| Jogador | Round | Step | PPO executou | Recomendação |
|---|---|---:|---|---|
| Jogador 1 | 4-2 | 10 | PASS | HOLD |

| Jogador | Round | Step | Ação | Campeão | Disponível | Δ ouro direto | Juros perdidos | Oportunidade | Board | Sobrevivência | Streak | Composição | Upgrade | Postura | Score custo direto | Score juros | Score oportunidade | Total | Selecionado |
|---|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Jogador 1 | 4-2 | 10 | HOLD | -1 | True | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.24 | 0 | 0 | 0 | 0.24 | True |
"""
        economy = """| Jogador | Round | Step | Postura | Confiança |
|---|---|---:|---|---:|
| Jogador 1 | 4-2 | 10 | ACCUMULATE_RESOURCES | 0.8 |
"""
        documents = {"audit_acoes.md": actions, "audit_economia.md": economy}
        audit.add_hold_baseline_report(documents)
        self.assertIn("audit_hold.md", documents)
        self.assertIn("HOLD candidates: **1**", documents["audit_hold.md"])
        self.assertIn("distinct values 1**", documents["audit_hold.md"])

    def test_unified_audit_generates_buy_xp_report_from_action_and_economy_docs(self):
        actions = """| Jogador | Round | Step | PPO executou | Recomendação | Campeão recomendado | Δ board (proxy) | Δ ouro direto | Juros perdidos | Custo oportunidade | Custo econômico líquido | HP (proxy) | Streak (proxy) | Confiança | Motivo |
|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Jogador 1 | 4-2 | 10 | PASS | BUY_XP | — | 0 | 4 | 0 | 0.25 | 4.25 | 0 | 0 | 0.8 | progress |

### Scores dos candidatos

| Jogador | Round | Step | Ação | Campeão | Disponível | Δ ouro direto | Juros perdidos | Oportunidade | Board | Sobrevivência | Streak | Composição | Upgrade | Postura | Score custo direto | Score juros | Score oportunidade | Total | Selecionado |
|---|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Jogador 1 | 4-2 | 10 | BUY_XP | -1 | True | 4 | 0 | 0.25 | 0.36 | 0.1 | 0.02 | 0 | 0.07 | 0.24 | -0.22 | 0 | -0.025 | 0.5 | True |
| Jogador 1 | 4-2 | 10 | BUY_UNIT | 12 | True | 2 | 0 | 0.35 | 0.2 | 0 | 0 | 0 | 0.1 | 0 | -0.11 | 0 | -0.035 | 0.3 | False |
"""
        economy = """| Jogador | Round | Step | Postura | Confiança | Pressão sobrevivência | Pressão board |
|---|---|---:|---|---:|---:|---:|
| Jogador 1 | 4-2 | 10 | INVEST_EXPERIENCE | 0.8 | 0.2 | 0.3 |
"""
        documents = {"audit_acoes.md": actions, "audit_economia.md": economy}
        audit.add_buy_xp_coverage_report(documents)
        self.assertIn("audit_buy_xp.md", documents)
        self.assertIn("BUY_XP candidates: **1**", documents["audit_buy_xp.md"])
        self.assertIn("Selected BUY_XP candidates: **1**", documents["audit_buy_xp.md"])
        self.assertIn("Economic posture context matched: **1**", documents["audit_buy_xp.md"])


class AuditReportHandoffTests(unittest.TestCase):
    def test_empty_report_is_reported_with_subprocess_diagnostics(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "audit_report.json"
            path.write_text("", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "relatório JSON vazio") as raised:
                load_audit_report(path, returncode=0, stderr="traceback: report serialization failed")
            self.assertIn("report serialization failed", str(raised.exception))

    def test_nonzero_process_exit_is_reported_before_attempting_json_parse(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "audit_report.json"
            path.write_text("", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "código 2") as raised:
                load_audit_report(path, returncode=2, stderr="audit crashed")
            self.assertIn("audit crashed", str(raised.exception))

    def test_malformed_json_includes_line_and_column_and_process_output(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "audit_report.json"
            path.write_text("{", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "JSON inválido") as raised:
                load_audit_report(path, returncode=0, stdout="audit finished")
            self.assertIn("linha 1, coluna 2", str(raised.exception))
            self.assertIn("audit finished", str(raised.exception))

    def test_valid_report_is_loaded_as_object(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "audit_report.json"
            path.write_text('{"entries_read": 12}', encoding="utf-8")
            self.assertEqual(
                load_audit_report(path, returncode=0),
                {"entries_read": 12},
            )

    def test_non_object_json_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "audit_report.json"
            path.write_text("[]", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "objeto JSON"):
                load_audit_report(path, returncode=0)

    def test_atomic_json_report_write_preserves_previous_file_on_replace_failure(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "audit_report.json"
            path.write_text('{"previous": true}', encoding="utf-8")
            original_replace = audit.os.replace

            def fail_replace(source, target):
                raise PermissionError("temporary lock")

            audit.os.replace = fail_replace
            try:
                with self.assertRaises(PermissionError):
                    audit._write_json_report(path, {"new": True})
            finally:
                audit.os.replace = original_replace

            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), {"previous": True})
            self.assertEqual(list(Path(temp).glob(".audit_report.json.*.tmp")), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)


class AuditExecutionStatusTests(unittest.TestCase):
    def test_failed_execution_publishes_incomplete_status_and_invalidates_old_report(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "audit"
            output.mkdir()
            report_path = output / "audit_report.json"
            report_path.write_text(json.dumps({"resource_metrics": {"complete": True}}), encoding="utf-8")
            with patch("sys.argv", ["audit_viewer_match.py", str(root), "--out-dir", str(output)]):
                with patch.object(audit, "_run_main", side_effect=RuntimeError("stage interrupted")):
                    with self.assertRaisesRegex(RuntimeError, "stage interrupted"):
                        audit.main()
            status = json.loads((output / "audit_execution_status.json").read_text(encoding="utf-8"))
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(status["status"], "incomplete")
            self.assertFalse(status["complete"])
            self.assertFalse(report["resource_metrics"]["complete"])
            self.assertEqual(report["execution_status"]["status"], "incomplete")

    def test_successful_execution_marks_status_completed(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "audit"
            output.mkdir()
            with patch("sys.argv", ["audit_viewer_match.py", str(root), "--out-dir", str(output)]):
                with patch.object(audit, "_run_main", return_value=0):
                    self.assertEqual(audit.main(), 0)
            status = json.loads((output / "audit_execution_status.json").read_text(encoding="utf-8"))
            self.assertEqual(status["status"], "completed")
            self.assertTrue(status["complete"])



    def test_player_log_audit_resumes_after_last_completed_player(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            first = root / "player_1_log.tft"
            second = root / "player_2_log.tft"
            first.write_text("legacy log one", encoding="utf-8")
            second.write_text("legacy log two", encoding="utf-8")

            def record_text(path, report, max_actions=None):
                report.setdefault("processed_players", []).append(path.name)

            # Simulate an interruption after player 1 and resume from its
            # persisted report snapshot. Player 1 must not be audited twice.
            report = {"issues": [], "players_seen": set(), "log_files": [],
                      "processed_players": [first.name]}
            completed = []
            with patch.object(audit, "audit_text", side_effect=record_text):
                count = audit.audit_session_inputs(
                    [first, second], [], report, 20, 10,
                    start_after=1, on_player_complete=completed.append,
                )

            self.assertEqual(count, 2)
            self.assertEqual(report["processed_players"], [first.name, second.name])
            self.assertEqual(completed, [2])

    def test_sqlite_coverage_profiles_all_eight_players_without_jsonl(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            store = ViewerSQLiteStore(root / "viewer_session.sqlite3", match_id="coverage-eight")
            store.set_metadata({"termination_status": "completed", "finished": True})
            events = []
            for player_id in range(8):
                events.append({
                    "schema_version": 1, "match_id": "coverage-eight",
                    "player_id": player_id, "player_number": player_id + 1,
                    "sequence_id": 1, "step": 0, "round": 1, "stage": 1,
                    "event_type": "match_started", "timestamp": "10:00:00",
                    "tag": "round_msg", "payload": {
                        "state": {"board": [], "bench": []},
                        "gold": 10 + player_id,
                    },
                })
                (root / f"player_{player_id + 1}_log.tft").write_text(
                    f"player {player_id + 1}", encoding="utf-8"
                )
            store.append_player_events(events)
            store.close()
            # A malformed legacy sidecar must not be opened by the SQLite coverage path.
            (root / "composition_diagnostics.jsonl").write_text("{not-json", encoding="utf-8")

            audit_result = build_sqlite_session_coverage_audit(
                root, player_log_paths=sorted(root.glob("player_*_log.tft"))
            )
            markdown = format_sqlite_session_coverage_markdown(audit_result)

            self.assertTrue(audit_result["complete"])
            self.assertEqual(audit_result["summary"]["expected_player_count"], 8)
            self.assertEqual(audit_result["summary"]["sqlite_player_count"], 8)
            self.assertEqual(audit_result["tables"]["player_events"]["record_count"], 8)
            self.assertIn("$.payload.gold", audit_result["tables"]["player_events"]["fields"])
            self.assertIn("Cobertura por jogador", markdown)
            self.assertIn("Jogadores esperados: 8", markdown)
            self.assertNotIn("composition_diagnostics.jsonl", markdown)
