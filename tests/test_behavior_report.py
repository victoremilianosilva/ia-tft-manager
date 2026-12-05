from viewer.behavior_report import (
    build_behavioral_report,
    format_behavioral_report_markdown,
    format_audit_html,
)


def _decision(player, step, *, action="BUY", gold_before=10, gold_after=7,
              hp_before=100, hp_after=96, round_number="2-1"):
    return {
        "player": player,
        "round": round_number,
        "step": step,
        "sequence_id": step + 100,
        "player_decision_sequence": step,
        "source_file": "player_1_log.json",
        "action_name": action,
        "strategy": "STABILIZE",
        "strategy_reason": "board pressure",
        "state_before": {
            "hp": hp_before, "gold": gold_before, "level": 4,
            "board": [{"occupied": True, "champion_id": "TFT_Test"}],
            "bench": [],
        },
        "state_after": {
            "hp": hp_after, "gold": gold_after, "level": 4,
            "board": [{"occupied": True, "champion_id": "TFT_Test"}],
            "bench": [],
        },
        "decision_context": {"hp": hp_before, "gold": gold_before, "level": 4},
        "reward": 0.25,
        "reward_components": {"action": 0.1, "combat": 0.15},
        "legal_action_audit": {
            "chosen_type_enabled": True,
            "chosen_action_fully_validated": True,
        },
        "unit_changes": {"added": [], "removed": []},
    }


def test_behavior_report_explains_multiple_players_and_links_findings():
    report = {
        "source": "match-fixture",
        "session_metadata": {
            "match_id": "match-a",
            "termination_status": "completed",
            "termination_reason": "engine_finished",
            "last_round": "6-1",
            "last_step": 900,
        },
        "decision_timeline": [
            _decision("Jogador 1", 10),
            _decision("Jogador 1", 11, action="REROLL", gold_before=7, gold_after=5),
            _decision("Jogador 2", 20, action="BUY_XP"),
        ],
        "issues": [{
            "player": "Jogador 1", "round": "2-1", "step": 11,
            "severity": "HIGH", "code": "REROLL_LOOP", "message": "Rerolls repetidos sem progresso",
        }, {
            "player": "Sessão", "round": "?", "step": None,
            "severity": "HIGH", "code": "SESSION_COVERAGE",
            "message": "Coverage incomplete",
        }],
        "round_outcome_timeline": [{
            "player": "Jogador 1", "round": "2-1", "placement": 3,
            "combat_reward": -0.2,
        }],
        "action_evaluator_decision_metrics": {
            "decision_context_count": 3,
            "ppo_action_count": 3,
            "matched_action_count": 2,
            "evaluator_status_counts": {"matched": 2, "stale": 1},
        },
        "strategic_planner_decision_metrics": {
            "record_count": 2, "correlated_record_count": 1,
        },
        "economic_controller_decision_metrics": {
            "decision_context_count": 2, "correlated_action_count": 1,
        },
        "execution_status": {"status": "completed", "complete": True},
    }

    result = build_behavioral_report(report)
    player = result["players"]["Jogador 1"]
    assert player["decision_count"] == 2
    assert player["action_distribution"] == {"BUY": 1, "REROLL": 1}
    assert player["gold_delta"]["mean"] == -2.5
    assert player["representative_decisions"][0]["issue_codes"] == ["REROLL_LOOP"]
    assert player["findings"][0]["message"] == "Rerolls repetidos sem progresso"
    assert player["findings"][0]["source_reference"]["source_file"] == "player_1_log.json"
    assert player["findings_truncated_count"] == 0
    assert result["summary"]["players"] == 2
    assert "Sessão" not in result["players"]
    assert player["round_outcomes"][0]["relationship"] == "correlation_only_not_causality"
    assert result["summary"]["evaluator"]["matched_actions"] == 2
    assert "target de treinamento" in result["summary"]["evaluator"]["interpretation"]
    assert "Jogador 2" in result["players"]


def test_behavior_report_keeps_missing_producers_unavailable_not_zero():
    result = build_behavioral_report({
        "decision_timeline": [_decision("Jogador 1", 1)],
        "issues": [],
        "round_outcome_timeline": [],
        "session_metadata": {"termination_status": "unknown"},
    })
    summary = result["summary"]
    assert summary["evaluator"]["matched_actions"] is None
    assert summary["planner"]["decision_count"] is None
    assert summary["economic_controller"]["execution_count"] is None
    assert result["players"]["Jogador 1"]["reward"]["mean"] == 0.25
    assert any("Evaluator indisponível" in item for item in result["limitations"])
    assert any("não está comprovado" in item for item in result["limitations"])
    assert any("não conclusivo" in item for item in result["limitations"])


def test_behavior_report_marks_truncated_session_and_markdown_explains_evidence():
    result = build_behavioral_report({
        "decision_timeline": [_decision("Jogador 1", 1)],
        "issues": [],
        "round_outcome_timeline": [],
        "session_metadata": {
            "match_id": "match-truncated",
            "termination_status": "running",
            "last_round": "4-2",
        },
        "artifact_coverage_metrics": {"complete": False, "status": "incomplete"},
    })
    markdown = format_behavioral_report_markdown(result)
    assert "não está comprovado" in markdown
    assert "Limitações e qualidade da evidência" in markdown
    assert "correlação; não prova causalidade" in markdown
    assert "baseline observacional" in markdown
    assert "Auditoria de cobertura incompleta" in markdown


def test_consolidated_html_export_has_navigable_table_of_contents():
    html = format_audit_html({
        "audit_relatorio_comportamental.md": (
            "# Relatório comportamental\n\n## Jogador 1\n\n- Decisões: 10"
        ),
        "audit_economia.md": "# Economia\n\nDados observados.",
    })
    assert '<html lang="pt-BR">' in html
    assert "<nav>" in html
    assert 'href="#chapter-001"' in html
    assert 'id="chapter-001"' in html
    assert "Jogador 1" in html
    assert "Dados observados." in html
