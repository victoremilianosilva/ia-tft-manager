from scripts.audit_viewer_match import (
    markdown_full_report,
    load_action_evaluator_context_records,
    build_consolidated_quality_audit,
)
from viewer.integrated_audit import (
    build_action_evaluator_decision_audit,
    format_action_evaluator_decision_audit,
    build_economic_controller_decision_audit,
    format_economic_controller_decision_audit,
    build_strategic_planner_decision_audit,
    format_strategic_planner_decision_audit,
)
from viewer.session import _shadow_evaluator_context_for_decision
from viewer.partitioned_artifacts import PartitionedJsonlWriter


def test_full_report_keeps_summary_and_adds_decision_evidence():
    report = {
        "source": "match-fixture",
        "log_files": ["player_1_log.json"],
        "players_seen": ["1"],
        "entries_read": 1,
        "diagnostics_missing": 0,
        "issues": [{
            "severity": "MEDIUM", "code": "EXAMPLE", "player": "Jogador 1",
            "round": "2-1", "step": 7, "message": "review", "evidence": {"gold": 12},
        }],
        "notes": [],
        "decision_timeline": [{
            "player": "Jogador 1", "round": "2-1", "step": 7, "sequence_id": 8,
            "timestamp": "12:00:00", "action": [0, 1, 0, 0, 0, 0],
            "action_name": "BUY", "strategy": "STABILIZE", "strategy_reason": "board",
            "reward": 0.25,
            "decision_context": {"gold": 12, "level": 4},
            "state_before": {"gold": 12, "board": [{"occupied": True, "champion_id": "A", "uuid": "u1", "star": 1}]},
            "state_after": {"gold": 9, "board": [{"occupied": True, "champion_id": "A", "uuid": "u1", "star": 1}],
                            "bench": [], "comp_direction": "A"},
            "legal_action_audit": {"chosen_type_enabled": True, "raw_mask": {"type_mask": [1, 1]}},
            "action_mask_before": {"type_mask": [1, 1]},
            "action_mask_after": {"type_mask": [1, 0]},
            "policy_diagnostics": {"entropy": 0.2},
            "reward_components": {"action": 0.25, "combat": 0.0, "placement": 0.0},
            "economic_diagnostics": {"action_cost": 3, "reason_code": "PURCHASE_COMPATIBLE"},
            "unit_changes": {"added": [], "removed": []},
            "composition_diagnostics": {"unit_fit": {"focus_fit_score": 1.0}},
            "item_audit": {"inventory_after": ["item_a"]},
        }],
    }

    full = markdown_full_report(report)
    assert full.startswith("# Auditoria da partida TFT")
    assert "## Evidências resumidas dos achados" in full
    assert "Legalidade: tipo permitido" in full
    assert '"type_mask": [' not in full
    assert '"focus_fit_score": 1.0' not in full
    assert '"inventory_after": [' not in full
    assert "Evidência adicional: gold=12" in full
    assert "Campos ausentes são exibidos" in full


def test_full_report_handles_empty_decision_timeline():
    full = markdown_full_report({
        "source": "legacy",
        "log_files": [],
        "players_seen": [],
        "entries_read": 0,
        "diagnostics_missing": 0,
        "issues": [],
        "notes": [],
        "decision_timeline": [],
    })
    assert "Decisões com timeline: 0" in full
    assert "~~~json" not in full



def test_main_audit_loads_exact_decision_contexts_and_publishes_evaluator_chapter(tmp_path):
    writer = PartitionedJsonlWriter(tmp_path / "decision_context.jsonl")
    writer.append({
        "record_type": "policy_decision_context",
        "match_id": "match-a",
        "player_id": 0,
        "round": 3,
        "player_decision_sequence": 20,
        "shadow_evaluator_at_decision": {"status": "stale", "stale_reason": "snapshot_stale"},
    })
    writer.append({"record_type": "unrelated_record"})
    writer.close()

    records = load_action_evaluator_context_records(tmp_path)
    assert len(records) == 1
    assert records[0]["player_decision_sequence"] == 20

    identity = {
        "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
        "composition_id": "comp-a", "composition_version": 4,
    }
    shadow = {
        "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
        "composition_id": "comp-a", "composition_version": 4,
        "action_evaluator_comparison": {
            "baseline": {
                "recommended_action": 6,
                "candidate_scores": [{
                    "kind": 1, "champion_id": "TFT_Test_Briar",
                    "total_score": 1.2, "selected": True,
                }],
            },
            "contextual": {
                "identity": identity,
                "recommended_action": 1,
                "recommended_champion_id": "TFT_Test_Briar",
                "rationale": "native_board_upgrade",
                "candidates": [{
                    "kind": 1, "champion_id": "TFT_Test_Briar",
                    "candidate_id": "briar-buy", "selected": True,
                    "components": {
                        "total_score": 2.4,
                        "opportunity_cost_available": True,
                        "opportunity_cost": 1.5,
                    },
                }],
            },
            "candidate_generation": {"candidates": [{"candidate_id": "briar-buy"}]},
            "comparison": {
                "comparison_available": True,
                "same_initial_candidate_set": True,
                "diverged": True,
            },
            "native_action_resolution": {
                "resolution": {"accepted": True, "reason": "identity_and_mask_valid"},
                "validation": {"reason": "validated"},
                "execution": {"attempted": False, "status": "not_attempted_shadow_only"},
                "shadow_only": True,
            },
        },
    }
    context = {
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 9, "decision_sequence": 20,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 4,
        "shadow_evaluator_at_decision": _shadow_evaluator_context_for_decision(
            {"shadow_composition": shadow}
        ),
    }
    action = {
        "match_id": "match-a", "player": "Jogador 1", "round": 3,
        "step": 10, "player_decision_sequence": 9,
        "decision_sequence": 20, "engine_match_id": 42,
        "composition_id": "comp-a", "composition_version": 4,
        "action_name": "BUY",
        "legal_action_audit": {"action_source": "policy"},
    }
    decision_audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="match-a"
    )
    evaluator_markdown = format_action_evaluator_decision_audit(decision_audit)
    consolidated = build_consolidated_quality_audit({
        "audit_action_evaluator_por_decisao.md": evaluator_markdown,
        "audit_sessao_integrado.md": "# Auditoria integrada\\n\\nEncerramento e correlação.",
    })
    index = consolidated["audit_qualidade_partida.md"]
    chapters = [
        body for name, body in consolidated.items()
        if name.startswith("audit_qualidade_partida_capitulo_")
    ]
    assert "Action Evaluator Por Decisão Ppo" in index
    assert "Auditoria Integrada" in index
    assert any("TFT_Test_Briar" in body for body in chapters)
    assert any("native_board_upgrade" in body for body in chapters)
    assert any("1.5" in body for body in chapters)
    assert any("accepted: identity_and_mask_valid" in body for body in chapters)

def test_economic_controller_decision_audit_is_published_in_consolidated_main_report():
    decision_audit = build_action_evaluator_decision_audit([], [], match_id="match-a")
    economic_audit = build_economic_controller_decision_audit(decision_audit, [])
    consolidated = build_consolidated_quality_audit({
        "audit_economia.md": format_economic_controller_decision_audit(economic_audit),
        "audit_sessao_integrado.md": "# Auditoria integrada\n\nEconomic Controller por decisão.",
    })
    index = consolidated["audit_qualidade_partida.md"]
    chapters = [
        body for name, body in consolidated.items()
        if name.startswith("audit_qualidade_partida_capitulo_")
    ]
    assert "Audit Economia" in index
    assert any("# Economic Controller — auditoria por decisão" in body for body in chapters)
    assert any("not_evaluated" in body for body in chapters)



def test_strategic_planner_audit_is_published_as_a_consolidated_chapter():
    planner_audit = build_strategic_planner_decision_audit([], {"records": []})
    consolidated = build_consolidated_quality_audit({
        "audit_strategic_planner.md": format_strategic_planner_decision_audit(planner_audit),
        "audit_sessao_integrado.md": "# Auditoria integrada\\n\\nStrategic Planner por decisão.",
    })
    index = consolidated["audit_qualidade_partida.md"]
    chapters = [
        body for name, body in consolidated.items()
        if name.startswith("audit_qualidade_partida_capitulo_")
    ]
    assert "Strategic Planner" in index
    assert any("# Strategic Planner — auditoria por decisão" in body for body in chapters)
    assert any("Nenhum payload strategic_planner_decision" in body for body in chapters)
