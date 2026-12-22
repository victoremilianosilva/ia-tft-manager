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
    assert metrics["position_warning_occurrences_active"] == 2
    assert metrics["position_warning_occurrences_outside_active_window"] == 1
    assert sum(metrics["position_warnings"].values()) == 2
    assert sum(issue["code"] == "TEXT_POSITION_WARNING" for issue in report["issues"]) == 2
