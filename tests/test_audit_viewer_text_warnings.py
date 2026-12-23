from __future__ import annotations

from pathlib import Path

from scripts.audit_viewer_match import audit_text


def test_full_log_warnings_are_reconciled_with_active_action_window(tmp_path: Path):
    path = tmp_path / "player_1_log.tft"
    path.write_text(
        "\n".join([
            "--- CONFIGURAÇÃO DO TABULEIRO ---",
            "⚠️ Sem frontline",
            "[00:00:01] COMPROU: Unidade | Rew: 0.1",
            "⚠️ Sem backline",
            "[00:00:02] PASSOU TURNO | Rew: 0.0",
            "⚠️ Carry exposto na frontline",
        ]) + "\n",
        encoding="utf-8",
    )
    report = {"players_seen": set(), "log_files": [], "issues": []}

    audit_text(path, report, max_actions=1)

    metrics = report["text_log_metrics"]["Jogador 1"]
    assert metrics["position_warning_occurrences_raw"] == 3
    assert metrics["position_warning_occurrences_active"] == 1
    assert metrics["position_warning_occurrences_outside_active_window"] == 1
    assert metrics["position_warning_occurrences_unprocessed"] == 1
    assert sum(metrics["position_warnings"].values()) == 2
    assert sum(issue["code"] == "TEXT_POSITION_WARNING" for issue in report["issues"]) == 2


def test_position_warnings_are_classified_by_action_window_and_duplicates(tmp_path: Path):
    path = tmp_path / "player_2_log.tft"
    path.write_text(
        "\\n".join([
            "--- CONFIGURAÇÃO DO TABULEIRO ---",
            "⚠️ Sem frontline",
            "[00:00:01] MOVE BOARD 1 -> 2 | Rew: -0.1",
            "⚠️ Carry exposto",
            "⚠️ Carry exposto",
            "[00:00:02] PASSOU TURNO | Rew: 0.0",
            "⚠️ Sem frontline",
            "--- ITENS ---",
            "Componentes: nenhum",
            "FIM DO ROUND 2-1 | GOLD: 10",
            "--- CONFIGURAÇÃO DO TABULEIRO ---",
            "⚠️ Sem frontline",
        ]) + "\\n",
        encoding="utf-8",
    )
    report = {"players_seen": set(), "log_files": [], "issues": []}
    audit_text(path, report)
    metrics = report["text_log_metrics"]["Jogador 2"]
    assert metrics["position_warning_occurrences_raw"] == 5
    assert metrics["position_warning_occurrences_active"] == 3
    assert metrics["position_warning_occurrences_outside_active_window"] == 2
    assert metrics["position_warning_occurrences_duplicate"] == 1
    assert metrics["position_warning_classifications"] == {
        "outside_active_action_window": 1,
        "active_action_window": 2,
        "repeated_in_same_action_window": 1,
        "repeated_outside_action_window": 1,
    }
    move_event = next(item for item in report["decision_timeline"] if item["action"] == "MOVE_BOARD")
    assert len(move_event["position_warnings"]) == 2
    assert move_event["position_warnings"][1]["duplicate_in_scope"] is True
