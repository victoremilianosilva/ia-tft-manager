from viewer.audit_context_export import (
    MAX_PLAYER_MARKDOWN_BYTES,
    build_context_markdown_documents,
)


def _fixture_report():
    unit_before = {
        "champion_id": "TFT_Aatrox", "uuid": "unit-a", "star": 2,
        "items": ["ItemA"], "occupied": True,
    }
    unit_after = {
        "champion_id": "TFT_Aatrox", "uuid": "unit-a", "star": 2,
        "items": ["ItemA"], "occupied": True,
    }
    decision = {
        "player": "Jogador 1", "round": "2-1", "step": 14,
        "player_decision_sequence": 5, "decision_sequence": 12,
        "engine_match_id": "engine-match-1", "composition_id": "comp-a",
        "composition_version": 3, "action_name": "BUY", "strategy": "STABILIZE",
        "strategy_reason": "preservar HP",
        "decision_context": {
            "hp": 62, "level": 6, "xp": 12, "gold": 18,
            "interest_if_resolved_now": 1, "board_power": 42.5,
            "composition_direction": "Aatrox", "composition_focus": "frontline",
        },
        "economic_diagnostics": {
            "gold_before": 18, "gold_after": 14, "gold_delta": -4,
            "action_cost": 4, "interest_if_resolved_before": 1,
            "interest_if_resolved_after": 1, "potential_interest_delta": 0,
            "action_expected_opportunity_cost": 2.5,
        },
        "reward_components": {
            "action": 0.1, "combat": -0.2, "placement": 0.0, "returned_reward": -0.1,
        },
        "state_before": {"gold": 18, "board": [unit_before], "bench": []},
        "state_after": {"gold": 14, "board": [unit_after], "bench": []},
        "unit_changes": {"added": [], "removed": []},
        "composition_diagnostics": {},
        "source_payload": {"payload_marker": "must_not_dump_full_payload"},
    }
    trace = {
        "identity": {
            "player_id": 0, "round": 1, "player_decision_sequence": 5,
            "engine_match_id": "engine-match-1", "decision_sequence": 12,
        },
        "evaluator": {
            "comparisons": {"baseline": "divergence", "contextual": "match"},
            "baseline": {"recommended_action": "HOLD"},
            "contextual": {"recommended_action": "BUY_UNIT"},
        },
        "evaluator_evidence_delivery": {
            "status": "delivered",
            "domains": {"economy_and_progression": {"status": "present"}},
        },
        "composition_evidence": {},
        "ppo": {
            "policy_input": {"gold": 18, "hp": 62, "observation": [0.0, 1.0, 2.0]},
            "policy_output": {"value": 0.4, "action_probabilities": [0.2, 0.8]},
        },
        "outcomes": [{"placement": 3, "damage_to_player": 4}],
    }
    return {
        "decision_timeline": [decision],
        "end_to_end_decision_trace": {"records": [trace]},
        "end_to_end_decision_trace_metrics": {
            "decision_count": 1, "status_counts": {"matched": 1},
            "evidence_domain_counts": {"economy": 1},
        },
        "round_outcome_timeline": [{
            "player": "Jogador 1", "round": "2-1",
            "source_payload": {
                "combat_evidence": {
                    "combat_sequence": 9, "damage_event_count": 1,
                    "damage_events_truncated": False,
                    "damage_events": [{
                        "source_unit_uuid": "unit-a", "target_unit_uuid": "enemy-b",
                        "final_damage": 123.5, "raw_damage": 140.0,
                        "critical": True, "ability_damage": True,
                    }],
                    "unit_damage_summary": [{
                        "unit_uuid": "unit-a", "damage_dealt": 123.5,
                        "damage_taken": 7.0, "damage_events": 1,
                        "critical_hits": 1, "ability_hits": 1,
                    }],
                },
            },
        }],
    }


def test_compact_context_markdown_contains_decision_cost_units_and_damage():
    docs = build_context_markdown_documents(_fixture_report())
    index = docs["audit_contexto_compacto_index.md"]
    player = docs["audit_contexto_player_1.md"]

    assert "audit_contexto_player_1.md" in index
    assert "HP=62" in player
    assert "custo=4" in player
    assert "opportunity_cost=2.5" in player
    assert "PPO × Evaluator" in player
    assert "PPO input observado" in player
    assert "PPO output observado" in player
    assert "Resultado temporal correlacionado" in player
    assert "TFT_Aatrox" in player
    assert "dano causado=123.5" in player
    assert "123.5" in player
    assert "must_not_dump_full_payload" not in player
    assert len(player.encode("utf-8")) <= MAX_PLAYER_MARKDOWN_BYTES


def test_compact_context_markdown_is_bounded_for_large_timelines():
    report = _fixture_report()
    base = report["decision_timeline"][0]
    report["decision_timeline"] = [
        {**base, "step": step, "player_decision_sequence": step,
         "decision_context": {**base["decision_context"], "strategy_reason": "x" * 1000}}
        for step in range(300)
    ]
    docs = build_context_markdown_documents(report)
    player = docs["audit_contexto_player_1.md"]

    assert len(player.encode("utf-8")) <= MAX_PLAYER_MARKDOWN_BYTES
    assert "Decisões não detalhadas" in player
