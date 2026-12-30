import pytest
from pathlib import Path

from hierarchical_rollout_contract import STRATEGY_CHOICES
from semantic_observation import (
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_GLOBAL_FEATURES,
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_STATE_CONTRACT_ID,
    SEMANTIC_STATE_CONTRACT_VERSION,
)
from viewer.excess_gold_audit import (
    SHOP_ENTITY_START,
    build_excess_gold_audit,
    format_excess_gold_audit,
    load_excess_gold_trace_records_from_sqlite_sessions,
)
from viewer.sqlite_store import ViewerSQLiteStore


def _record(
    *,
    match="match-a",
    player=0,
    round_number=3,
    sequence=7,
    gold=150,
    gold_after=None,
    action="PASS",
    hp=70,
    hp_after=None,
    board_power=0.55,
    board_power_after=None,
    level=7,
    target_level=8,
    win_streak=0,
    loss_streak=0,
    buy_legal=True,
    shop_legal=True,
    useful_shop_candidate=True,
    xp_legal=True,
    cost=0,
    strategy="ACCUMULATE_RESOURCES",
    placement=None,
):
    strategy_id = STRATEGY_CHOICES.index(strategy)
    numeric = [0.0] * SEMANTIC_NUMERIC_DIM
    numeric[0] = hp / 100.0
    numeric[8] = win_streak / 10.0
    numeric[9] = loss_streak / 10.0
    numeric[5] = gold / 200.0
    numeric[10] = gold / 200.0
    numeric[11] = min(gold // 10, 5) / 5.0
    champion_ids = [0] * 42
    shop_mask = [False] * 5
    type_mask = [False] * 9
    type_mask[0] = buy_legal
    type_mask[1] = True
    type_mask[2] = xp_legal
    shop_mask[0] = shop_legal
    if useful_shop_candidate:
        offset = SHOP_ENTITY_START
        numeric[offset + 0] = 1.0
        numeric[offset + 2] = 1.0  # cost 5, normalized
        numeric[offset + 5] = 1.0
        numeric[offset + 6] = 1.0
        numeric[offset + 7] = 1.0
        numeric[offset + 39] = 0.9
        numeric[offset + 40] = 1.0
        champion_ids[37] = 123
    before = {
        "gold": gold, "hp": hp, "level": level, "board_power": board_power,
        "xp": 4, "win_streak": win_streak, "loss_streak": loss_streak,
    }
    after = {
        "gold": gold if gold_after is None else gold_after,
        "hp": hp, "level": level, "board_power": (
            board_power if board_power_after is None else board_power_after
        ),
    }
    outcome = []
    if hp_after is not None or placement is not None:
        outcome.append({
            "round": round_number,
            "placement": placement,
            "state_after": {
                "hp": hp_after, "placement": placement,
                "board_power": board_power_after if board_power_after is not None else board_power,
            },
        })
    return {
        "identity": {
            "match_id": match, "player_id": player, "round": round_number,
            "stage": 2, "player_decision_sequence": sequence, "engine_match_id": 77,
            "engine_instance_id": "engine-a", "decision_sequence": 100 + sequence,
        },
        "status": {"action_context": "matched"},
        "ppo": {
            "action": action, "executed_action": action,
            "state_before": before, "state_after": after,
            "economy_context": {
                "gold": gold, "level": level, "xp": 4,
                "win_streak": win_streak,
                "loss_streak": loss_streak,
                "gold_before_interest": gold,
                "interest_if_resolved_now": min(gold // 10, 5),
            },
            "strategy_context_native_facts": {
                "source": "native_player_state",
                "identity": {
                    "match_id": match, "player_id": player,
                    "player_decision_sequence": sequence,
                    "engine_instance_id": "engine-a", "engine_match_id": 77,
                    "decision_sequence": 100 + sequence,
                    "engine_round": round_number, "player_round": round_number,
                },
                "hp": hp, "win_streak": win_streak, "loss_streak": loss_streak,
            },
            "economic_diagnostics": {
                "action_cost": cost,
                "gold_before_interest": gold,
                "interest_if_resolved_before": min(gold // 10, 5),
                "interest_if_resolved_after": min((gold if gold_after is None else gold_after) // 10, 5),
            },
            "reward_trace": {
                "contract_id": "tft.ppo.reward-trace", "contract_version": 1,
                "source_action_event_id": "action-event-7",
                "raw_components": {"economy": 0.013, "opportunity_cost": -0.012},
                "component_presence": {"economy": "available", "opportunity_cost": "available"},
                "component_sources": {"economy": "action-event-7", "opportunity_cost": "action-event-7"},
                "reconciliation_delta": 0.0, "ppo_received_reward": 0.03,
            },
            "strategic_coherence_reward": {
                "contract_id": "tft.ppo.strategic-coherence",
                "contract_version": 1,
                "evidence_available": True,
                "ppo_reward_applied": True,
                "components": {"continuity": 0.004, "justified_pivot": 0.0, "total": 0.004},
            },
            "economic_contextual_reward": {
                "contract_id": "tft.ppo.economic-contextual",
                "contract_version": 1,
                "evidence_available": True,
                "evaluator_independent": True,
                "ppo_reward_applied": True,
                "interest": 0.01,
                "xp": 0.005,
                "shop_opportunity": -0.002,
                "total": 0.013,
                "causal_action_event_id": "action-event-7",
            },
            "legal_action_audit": {
                "action_source": "policy",
                "chosen_action_fully_validated": True,
            },
            "policy_diagnostics": {"status": "policy_selected"},
            "policy_input": {
                "action_masks": {"type_mask": type_mask, "shop_mask": shop_mask},
                "semantic_state": {
                    "contract_id": SEMANTIC_STATE_CONTRACT_ID,
                    "numeric": numeric,
                    "champion_ids": champion_ids,
                },
                "hierarchical": {"active_strategy_id": strategy_id},
            },
            "semantic_input": {
                "valid": True,
                "contract_id": SEMANTIC_STATE_CONTRACT_ID,
                "contract_version": SEMANTIC_STATE_CONTRACT_VERSION,
                "numeric_dim_declared": SEMANTIC_NUMERIC_DIM,
                "numeric_dim_observed": SEMANTIC_NUMERIC_DIM,
            },
            "future_projection_delivery": {
                "status": "provided",
                "source": "native_player_state",
                "fields": {"future_projection_horizon": 2},
            },
            "strategy_decision": {
                "decision_valid": True,
                "boundary": True,
                "boundary_reason": "initial",
                "previous_strategy_id": -1,
                "sampled_strategy_id": strategy_id,
                "sampled_strategy": strategy,
                "active_strategy_id": strategy_id,
                "active_strategy": strategy,
                "transition": True,
                "strategy_log_probability": -1.0,
                "strategy_context": [0.25, 0.1],
                "head_identity": {
                    "player_id": player, "round": round_number,
                    "player_decision_sequence": sequence,
                    "engine_instance_id": "engine-a", "episode_id": 77,
                    "decision_sequence": 100 + sequence,
                },
                "strategy_mask": [True, True, True, True, True],
                "strategy_pre_mask_logits": [0.1, 0.7, 0.3, 0.2, 0.0],
                "strategy_logits": [0.1, 0.7, 0.3, 0.2, 0.0],
                "strategy_probabilities": [0.1, 0.4, 0.2, 0.2, 0.1],
                "strategy_head_input_contract": "tft.ppo.strategy-head-input.v1",
                "strategy_head_input": [0.1, 0.2, 1.0, 0.0, 0.0, 0.0, 0.0],
                "strategy_recurrent_features": [0.1, 0.2],
                "strategy_previous_id_input": -1,
                "action_policy_conditioning": True,
            },
            "composition_plan": {
                "composition": {"identity": "Bruiser"},
                "target_level": {"selected": target_level},
                "policy_delivery": {
                    "composition_membership_in_semantic_encoder": True,
                    "target_level_in_semantic_encoder": True,
                },
            },
            "reward_components": {"action": 0.0},
        },
        "outcomes": outcome,
    }


def test_high_gold_retention_with_concrete_opportunity_tracks_hp_loss_without_causal_claim():
    record = _record(
        gold=150, action="PASS", hp=65, hp_after=42,
        board_power=0.6, board_power_after=0.52,
        placement=7,
    )
    audit = build_excess_gold_audit({"records": [record]})
    metrics = audit["by_match_player"]["match-a:player-0"]

    assert audit["decision_count"] == 1
    assert audit["status_counts"]["excess_retained_with_evidenced_opportunity"] == 1
    assert metrics["hoarding_rounds"] == [3]
    assert metrics["hp_loss_after_hoarding"] == 1
    assert metrics["board_power_declines_after_hoarding"] == 1
    assert metrics["missed_upgrade_opportunities"] == 1
    assert "associações temporais" in " ".join(audit["limitations"])


def test_healthy_player_investing_excess_is_counted_as_effective_spend_down():
    audit = build_excess_gold_audit([_record(
        gold=120, gold_after=116, action="BUY", cost=4,
        hp=95, board_power=0.6, board_power_after=0.72,
    )])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["classification"] == "excess_available_and_invested"
    assert row["excess_before"] == 70
    assert row["gold_spent"] == 4
    metrics = audit["by_match_player"]["match-a:player-0"]
    assert metrics["investments_with_immediate_benefit"] == 1


def test_emergency_reserve_breach_is_distinguished_from_ordinary_spending():
    audit = build_excess_gold_audit([_record(
        gold=40, gold_after=36, action="BUY_XP", cost=4,
        hp=22, loss_streak=3, strategy="EMERGENCY_INVESTMENT",
    )])
    assert audit["status_counts"]["spend_below_interest_cap_with_urgency"] == 1
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["below_interest_cap_spend_status"] == "urgent"
    assert "low_hp" in row["urgency_evidence"]


def test_retaining_excess_without_legal_or_useful_shop_opportunity_is_not_penalized():
    audit = build_excess_gold_audit([_record(
        gold=100, action="PASS", buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=False, hp=90,
        target_level=7, strategy="PRESERVE_LOSS_STREAK",
    )])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["classification"] == "no_legal_or_useful_opportunity_evidenced"


def test_policy_delivery_reconstructs_excess_feature_and_strategy_plan_context():
    audit = build_excess_gold_audit([_record(gold=150)])
    delivery = audit["by_match_player"]["match-a:player-0"]["decisions"][0]["delivery"]
    assert delivery["reserve_features_status"] == "delivered"
    assert delivery["gold_above_50_normalized"] == pytest.approx(0.5)
    assert delivery["strategy_context_status"] == "delivered"
    assert delivery["composition_membership_status"] == "delivered"
    assert delivery["target_level_status"] == "delivered"


def test_multi_match_and_multi_player_records_never_merge_identity_groups():
    records = [
        _record(match="match-a", player=0, sequence=1, gold=120, action="BUY", cost=4),
        _record(match="match-b", player=0, sequence=1, gold=120, action="BUY", cost=4),
        _record(match="match-a", player=1, sequence=1, gold=120, action="BUY", cost=4),
    ]
    audit = build_excess_gold_audit([
        {"records": [records[0]]},
        {"records": [records[1], records[2]]},
    ])
    assert audit["match_count"] == 2
    assert audit["player_match_count"] == 3
    assert set(audit["by_match_player"]) == {
        "match-a:player-0", "match-b:player-0", "match-a:player-1",
    }


def test_missing_policy_evidence_is_partial_not_assumed_zero_or_missing_opportunity():
    record = _record(gold=130)
    record["ppo"]["policy_input"]["semantic_state"]["numeric"] = []
    record["ppo"]["semantic_input"]["valid"] = False
    audit = build_excess_gold_audit([record])
    assert audit["status_counts"]["partial_evidence"] == 1


def test_markdown_reports_multi_match_metrics_and_limitations():
    audit = build_excess_gold_audit([
        _record(
            match="match-a", gold=120, action="BUY", cost=4,
            hp=65, hp_after=42, placement=7,
        ),
        _record(match="match-b", gold=100, action="PASS", buy_legal=False,
                shop_legal=False, useful_shop_candidate=False, xp_legal=False),
    ])
    markdown = format_excess_gold_audit(audit)
    assert "Partidas observadas: 2" in markdown
    assert "loja[0] id=123" in markdown
    assert "50 gold é tratado como referência" in markdown
    assert "HP 42" in markdown
    assert "place 7" in markdown
    assert "não prova de causalidade" in markdown
    assert "Avaliação da retenção de excesso" in markdown
    assert "Breakdown do reward econômico por decisão" in markdown
    assert "Trace consistente?" in markdown
    assert "justified_by_explicit_future_plan" in markdown
    assert "0.01" in markdown and "0.005" in markdown and "-0.002" in markdown



def test_investment_without_measurable_improvement_is_reported_without_inventing_penalty():
    record = _record(
        gold=130, gold_after=126, action="BUY", cost=4,
        board_power=0.6, board_power_after=0.6,
    )
    record["ppo"]["economic_diagnostics"]["measurable_improvement"] = False
    audit = build_excess_gold_audit([record])
    metrics = audit["by_match_player"]["match-a:player-0"]
    assert metrics["excess_invested_decisions"] == 1
    assert metrics["investments_without_immediate_benefit_evidence"] == 1
    assert metrics["investments_with_immediate_benefit"] == 0


def test_spending_exactly_at_interest_cap_is_ordinary_urgent_spending_not_reserve_breach():
    audit = build_excess_gold_audit([_record(
        gold=50, gold_after=46, action="BUY_XP", cost=4,
        hp=25, loss_streak=3, strategy="EMERGENCY_INVESTMENT",
    )])
    assert audit["status_counts"]["spend_below_interest_cap_with_urgency"] == 1
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["below_interest_cap_spend_status"] == "urgent"
    assert "low_hp" in row["urgency_evidence"]



def _write_sqlite_session(path, match_id, action, *, include_provenance=True):
    store = ViewerSQLiteStore(path, match_id=match_id)
    store.set_metadata({"termination_status": "completed", "finished": True})
    numeric = [0.0] * SEMANTIC_NUMERIC_DIM
    numeric[5] = 120 / 200.0
    numeric[10] = 120 / 200.0
    numeric[11] = 1.0
    champion_ids = [0] * 42
    offset = SHOP_ENTITY_START
    numeric[offset + 0] = 1.0
    numeric[offset + 2] = 1.0
    numeric[offset + 5] = 1.0
    numeric[offset + 6] = 1.0
    numeric[offset + 7] = 1.0
    numeric[offset + 39] = 0.9
    numeric[offset + 40] = 1.0
    champion_ids[37] = 123
    context = {
        "record_type": "policy_decision_context",
        "match_id": match_id,
        "player_id": 0,
        "decision_sequence": 1,
        "player_decision_sequence": 1,
        "engine_match_id": 77,
        "engine_instance_id": "engine-a",
        "round": 3,
        "stage": 2,
        "policy_semantic_contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "policy_semantic_contract_version": SEMANTIC_STATE_CONTRACT_VERSION,
        "policy_semantic_numeric_dim": SEMANTIC_NUMERIC_DIM,
        "policy_input": {
            "semantic_state": {
                "contract_id": SEMANTIC_STATE_CONTRACT_ID,
                "numeric": [numeric],
                "champion_ids": [champion_ids],
            },
            "action_masks": {
                "type_mask": [[True, True, True, False, False, False, True, False, False]],
                "shop_mask": [[True, False, False, False, False]],
            },
            "hierarchical": {"active_strategy_id": 1},
        },
        "native_player_state": {
            "gold": 120, "level": 7, "xp": 4, "win_streak": 0,
            "loss_streak": 0, "gold_before_interest": 120,
            "interest_if_resolved_now": 5,
        },
        "ppo_strategy_decision": {
            "active_strategy": "ACCUMULATE_RESOURCES",
            "action_policy_conditioning": True,
        },
        "composition_plan_context": {
            "composition": {"status": "available", "identity": "Bruiser", "version": 2},
            "target_level": {"status": "available", "selected": 8},
            "policy_delivery": {
                "composition_membership_in_semantic_encoder": True,
                "target_level_in_semantic_encoder": True,
            },
        },
        "policy_output": {"action_name": action},
    }
    store.append_decision_context([context])
    gold_after = 116 if action == "BUY" else 120
    board_after = 0.72 if action == "BUY" else 0.6
    store.append_player_events([
        {
            "player_id": 0, "sequence_id": 1, "step": 10, "round": 3,
            "stage": 2, "event_type": "action",
            "payload": {
                "action_name": action,
                "reward_audit": {
                    "player_reward": {
                        "reward_trace": {
                            "contract_id": "tft.ppo.reward-trace",
                            "contract_version": 1,
                            "source_action_event_id": "sqlite-action-event",
                            "raw_components": {"economy": 0.013, "opportunity_cost": -0.025},
                            "component_presence": {"economy": "available", "opportunity_cost": "available"},
                            "component_sources": {"economy": "sqlite-action-event", "opportunity_cost": "sqlite-action-event"},
                            "reconciliation_delta": 0.0,
                            "ppo_received_reward": 0.02,
                        },
                        "economic_contextual_reward": {
                            "contract_id": "tft.ppo.economic-contextual",
                            "contract_version": 1,
                            "evidence_available": True,
                            "evaluator_independent": True,
                            "ppo_reward_applied": True,
                            "interest": 0.01,
                            "xp": 0.005,
                            "shop_opportunity": -0.002,
                            "total": 0.013,
                            "causal_action_event_id": "sqlite-action-event",
                        },
                    },
                },
                "policy_diagnostics": {
                    "engine_match_id": 77, "engine_instance_id": "engine-a",
                    "player_decision_sequence": 1, "decision_sequence": 1,
                    **({"status": "policy_selected"} if include_provenance else {"status": "ok"}),
                },
                **({
                    "legal_action_audit": {
                        "action_source": "policy",
                        "chosen_action_fully_validated": True,
                    },
                } if include_provenance else {}),
                "economic_diagnostics": {
                    "action_cost": 4 if action == "BUY" else 0,
                    "measurable_improvement": action == "BUY",
                },
                "state_before": {"gold": 120, "hp": 90, "level": 7, "board_power": 0.6},
                "state_after": {
                    "gold": gold_after, "hp": 90, "level": 7,
                    "board_power": board_after,
                },
            },
        },
        {
            "player_id": 0, "sequence_id": 2, "step": 20, "round": 4,
            "stage": 2, "event_type": "round_finished",
            "payload": {
                "engine_match_id": 77, "engine_instance_id": "engine-a",
                "episode_id": 77,
                "state_after": {"hp": 82, "gold": gold_after, "placement": 4},
            },
        },
    ])
    store.close()


def test_sqlite_loader_aggregates_multiple_completed_matches_with_exact_player_identity(tmp_path):
    first = tmp_path / "match-a" / "viewer_session.sqlite3"
    second = tmp_path / "match-b" / "viewer_session.sqlite3"
    first.parent.mkdir()
    second.parent.mkdir()
    _write_sqlite_session(first, "match-a", "PASS")
    _write_sqlite_session(second, "match-b", "BUY")

    records = load_excess_gold_trace_records_from_sqlite_sessions([str(first), str(second)])
    audit = build_excess_gold_audit(records)

    assert len(records) == 2
    assert audit["match_count"] == 2
    assert audit["player_match_count"] == 2
    assert audit["by_match_player"]["match-a:player-0"]["decisions"][0]["action"] == "PASS"
    assert audit["by_match_player"]["match-b:player-0"]["decisions"][0]["action"] == "BUY"
    assert audit["by_match_player"]["match-a:player-0"]["decisions"][0]["outcome"]["hp_after"] == 82
    linked = audit["by_match_player"]["match-b:player-0"]["decisions"][0]["reward_trace"]
    assert linked["source_action_event_id"] == "sqlite-action-event"
    assert linked["economy"] == 0.013
    assert linked["economy_status"] == "available"
    assert linked["opportunity_cost"] == -0.025
    assert linked["opportunity_cost_status"] == "available"
    economic = audit["by_match_player"]["match-b:player-0"]["decisions"][0]["economic_reward"]
    assert economic["interest"] == 0.01
    assert economic["xp"] == 0.005
    assert economic["shop_opportunity"] == -0.002
    assert economic["total"] == 0.013
    assert economic["causal_action_event_id"] == "sqlite-action-event"



def test_excess_gold_audit_is_not_imported_by_training_hot_path():
    trainer_source = (
        Path(__file__).resolve().parents[1] / "trainer.py"
    ).read_text(encoding="utf-8")
    assert "viewer.excess_gold_audit" not in trainer_source



def test_multi_trace_aggregation_accepts_streaming_record_iterables():
    record = _record(gold=120, action="BUY", cost=4)
    audit = build_excess_gold_audit([{"records": iter([record])}])
    assert audit["decision_count"] == 1
    assert audit["match_count"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["decision_count"] == 1



def test_legal_xp_progress_is_an_opportunity_even_when_no_shop_purchase_is_legal():
    audit = build_excess_gold_audit([_record(
        gold=100, action="PASS", buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=True, level=7, target_level=8,
    )])
    assert audit["status_counts"]["excess_retained_with_evidenced_opportunity"] == 1



def test_legal_but_unidentified_shop_candidate_is_partial_not_no_opportunity():
    record = _record(
        gold=100, action="PASS", buy_legal=True, shop_legal=True,
        useful_shop_candidate=False, xp_legal=False,
    )
    numeric = record["ppo"]["policy_input"]["semantic_state"]["numeric"]
    numeric[SHOP_ENTITY_START] = 1.0
    numeric[SHOP_ENTITY_START + 5] = 0.0
    audit = build_excess_gold_audit([record])
    assert audit["status_counts"]["partial_evidence"] == 1



def test_duplicate_exact_decision_identity_is_counted_once_across_session_inputs():
    record = _record(gold=120, action="BUY", cost=4)
    audit = build_excess_gold_audit([record, record])
    assert audit["decision_count"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["decision_count"] == 1



def test_future_target_level_and_accumulation_strategy_distinguish_planned_retention():
    audit = build_excess_gold_audit([_record(
        gold=100, action="PASS", buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=False, level=7, target_level=8,
        strategy="ACCUMULATE_RESOURCES", hp=90,
    )])
    metrics = audit["by_match_player"]["match-a:player-0"]
    assert audit["status_counts"]["retention_aligned_with_future_target_level"] == 1
    assert metrics["planned_retention_decisions"] == 1



def test_forced_fallback_spending_is_not_attributed_to_ppo():
    record = _record(gold=120, gold_after=116, action="BUY", cost=4)
    record["ppo"]["legal_action_audit"]["action_source"] = "forced_or_fallback"
    audit = build_excess_gold_audit([record])
    assert audit["status_counts"]["non_policy_action"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["excess_invested_decisions"] == 0


def test_missing_action_provenance_is_partial_not_assumed_to_be_ppo():
    record = _record(gold=120, action="BUY", cost=4)
    record["ppo"].pop("legal_action_audit")
    record["ppo"].pop("policy_diagnostics")
    audit = build_excess_gold_audit([record])
    assert audit["status_counts"]["partial_evidence"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["excess_invested_decisions"] == 0


def test_sqlite_loader_does_not_infer_policy_action_when_provenance_is_missing(tmp_path):
    database = tmp_path / "missing-provenance" / "viewer_session.sqlite3"
    database.parent.mkdir()
    _write_sqlite_session(database, "missing-provenance", "BUY", include_provenance=False)

    records = load_excess_gold_trace_records_from_sqlite_sessions([str(database)])
    audit = build_excess_gold_audit(records)

    assert len(records) == 1
    assert records[0]["ppo"]["action_source"] is None
    assert audit["status_counts"]["partial_evidence"] == 1
    assert audit["by_match_player"]["missing-provenance:player-0"]["excess_invested_decisions"] == 0


def test_same_match_player_is_not_merged_across_engine_instances_or_episodes():
    first = _record(match="same-match", player=0, sequence=1, gold=120, action="BUY", cost=4)
    second = _record(match="same-match", player=0, sequence=1, gold=150, action="PASS", cost=0)
    second["identity"]["engine_instance_id"] = "engine-b"
    second["identity"]["engine_match_id"] = 88

    audit = build_excess_gold_audit([first, second])

    assert audit["decision_count"] == 2
    assert audit["player_match_count"] == 2
    assert len(audit["by_match_player"]) == 2
    assert sum(
        metrics["decision_count"] for metrics in audit["by_match_player"].values()
    ) == 2


def test_repeated_100_to_200_gold_retention_tracks_cumulative_hp_and_board_decline():
    records = [
        _record(
            match="long-match", player=2, round_number=4, sequence=12,
            gold=120, action="PASS", hp=72, hp_after=61,
            board_power=0.62, board_power_after=0.58,
        ),
        _record(
            match="long-match", player=2, round_number=5, sequence=13,
            gold=200, action="PASS", hp=61, hp_after=39,
            board_power=0.58, board_power_after=0.46,
        ),
    ]

    audit = build_excess_gold_audit(records)
    metrics = audit["by_match_player"]["long-match:player-2"]

    assert metrics["hoarding_rounds"] == [4, 5]
    assert metrics["hp_loss_after_hoarding"] == 2
    assert metrics["board_power_declines_after_hoarding"] == 2
    assert metrics["excess_retained_decisions"] == 2
    assert audit["decision_count"] == 2


def test_generic_ok_status_is_not_treated_as_explicit_policy_provenance():
    record = _record(gold=120, action="BUY", cost=4)
    record["ppo"]["legal_action_audit"].pop("action_source")
    record["ppo"]["policy_diagnostics"]["status"] = "ok"

    audit = build_excess_gold_audit([record])

    assert audit["status_counts"]["partial_evidence"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["excess_invested_decisions"] == 0



def test_strategy_label_alone_never_proves_urgent_spending():
    audit = build_excess_gold_audit([_record(
        gold=40, gold_after=36, action="BUY", cost=4,
        hp=90, loss_streak=0, strategy="EMERGENCY_INVESTMENT",
    )])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["below_interest_cap_spend_status"] == "urgency_not_evidenced"
    assert row["urgency_evidence"] == []


def test_post_elimination_actions_are_excluded_from_economic_classification_and_metrics():
    record = _record(
        gold=40, gold_after=38, action="BUY", cost=2, hp=0, loss_streak=3,
    )
    audit = build_excess_gold_audit([record])
    metrics = audit["by_match_player"]["match-a:player-0"]
    row = metrics["decisions"][0]
    assert row["classification"] == "post_elimination_action_excluded"
    assert audit["status_counts"]["post_elimination_action_excluded"] == 1
    assert metrics["excess_invested_decisions"] == 0
    assert metrics["spend_below_interest_cap_with_urgency"] == 0
    assert metrics["spend_below_interest_cap_without_urgency_evidence"] == 0


def test_selected_action_is_not_reported_as_executed_without_execution_evidence():
    record = _record(gold=120, action="PASS", cost=0)
    record["ppo"].pop("executed_action")
    record["ppo"]["action"] = "BUY"
    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["proposed_action"] == "BUY"
    assert row["executed_action"] is None
    assert row["classification"] == "execution_evidence_unavailable"


def test_economic_decision_exposes_stage_interest_and_exact_reward_trace_link():
    record = _record(gold=120, gold_after=116, action="BUY", cost=4)
    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["identity"]["stage"] == 2
    assert row["gold_before_interest"] == 120
    assert row["interest_if_resolved_before"] == 5
    assert row["interest_if_resolved_after"] == 5
    assert row["reward_trace"] == {
        "contract_id": "tft.ppo.reward-trace",
        "contract_version": 1,
        "source_action_event_id": "action-event-7",
        "economy": 0.013,
        "economy_status": "available",
        "economy_source_event_id": "action-event-7",
        "opportunity_cost": -0.012,
        "opportunity_cost_status": "available",
        "opportunity_cost_source_event_id": "action-event-7",
        "reconciliation_delta": 0.0,
        "ppo_received_reward": 0.03,
    }




def test_retention_assessment_separates_confirmed_opportunity_planned_wait_and_unknown():
    opportunity = _record(
        gold=120, action="PASS", buy_legal=True, shop_legal=True,
        useful_shop_candidate=True, xp_legal=False, round_number=3, sequence=7,
    )
    planned = _record(
        gold=120, action="PASS", buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=False, level=7, target_level=8,
        round_number=4, sequence=8,
        strategy="ACCUMULATE_RESOURCES", hp=90,
    )
    unknown = _record(
        gold=120, action="PASS", buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=False, level=8, target_level=8,
        strategy="PRESERVE_WIN_STREAK", hp=90, round_number=5, sequence=9,
    )

    audit = build_excess_gold_audit([opportunity, planned, unknown])
    rows = [
        audit["by_match_player"]["match-a:player-0"]["decisions"][0],
        audit["by_match_player"]["match-a:player-0"]["decisions"][1],
        audit["by_match_player"]["match-a:player-0"]["decisions"][2],
    ]

    assert rows[0]["retention_assessment"] == "opportunity_confirmed"
    assert "affordable_actionable_shop_candidate" in rows[0]["retention_assessment_evidence"]
    assert rows[1]["retention_assessment"] == "justified_by_explicit_future_plan"
    assert rows[2]["retention_assessment"] == "inconclusive"
    assert audit["by_match_player"]["match-a:player-0"]["retention_opportunities_confirmed"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["retention_justified_by_explicit_future_plan"] == 1
    assert audit["by_match_player"]["match-a:player-0"]["retention_inconclusive"] == 1


def test_detailed_economic_reward_is_linked_to_the_same_policy_action_and_reward_trace():
    record = _record(gold=120, gold_after=116, action="BUY", cost=4)
    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["economic_reward"]["contract_id"] == "tft.ppo.economic-contextual"
    assert row["economic_reward"]["evaluator_independent"] is True
    assert row["economic_reward"]["ppo_reward_applied"] is True
    assert row["economic_reward"]["causal_action_event_id"] == row["reward_trace"]["source_action_event_id"]
    assert row["reward_trace"]["economy"] == row["economic_reward"]["total"]
    assert row["economic_reward"]["reward_trace_consistent"] is True



def test_xp_opportunity_requires_target_level_to_be_delivered_to_policy():
    record = _record(
        gold=120, action="PASS", buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=True, level=7, target_level=8,
    )
    record["ppo"]["composition_plan"]["policy_delivery"][
        "target_level_in_semantic_encoder"
    ] = False

    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["xp_opportunity"] is False
    assert row["retention_assessment"] == "inconclusive"
    assert row["strategy_economic_assessment"]["status"] == "resource_preservation_opportunity_evidence_incomplete"


def test_shop_opportunity_requires_the_expected_semantic_contract_version():
    record = _record(
        gold=120, action="PASS", buy_legal=True, shop_legal=True,
        useful_shop_candidate=True, xp_legal=False,
    )
    record["ppo"]["semantic_input"]["contract_version"] += 1

    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["shop_opportunities"] == []
    assert row["shop_opportunity_status"] == "semantic_candidates_unavailable"
    assert row["retention_assessment"] == "inconclusive"
    assert row["strategy_economic_assessment"]["status"] == "resource_preservation_opportunity_evidence_incomplete"



def test_strategy_decision_trace_validates_ppo_selection_and_persistence():
    selected = _record(strategy="ACCUMULATE_RESOURCES")
    audit = build_excess_gold_audit([selected])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["strategy_selection"]["status"] == "valid_ppo_selection_at_boundary"
    assert row["strategy_selection"]["active_strategy_id"] == 1
    assert row["strategy_selection"]["sampled_strategy_id"] == 1
    assert row["strategy_selection"]["action_policy_conditioning"] is True

    persisted = _record(strategy="ACCUMULATE_RESOURCES", round_number=4, sequence=8)
    decision = persisted["ppo"]["strategy_decision"]
    decision.update({
        "decision_valid": False,
        "boundary": False,
        "previous_strategy_id": 1,
        "previous_strategy": "ACCUMULATE_RESOURCES",
        "sampled_strategy_id": None,
        "sampled_strategy": None,
        "transition": False,
        "strategy_log_probability": 0.0,
    })
    audit = build_excess_gold_audit([persisted])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["strategy_selection"]["status"] == "valid_strategy_persistence"


def test_strategy_trace_rejects_name_id_mismatch_and_missing_conditioning():
    record = _record(strategy="ACCUMULATE_RESOURCES")
    decision = record["ppo"]["strategy_decision"]
    decision["active_strategy_id"] = 2
    decision["sampled_strategy_id"] = 2
    decision["action_policy_conditioning"] = False

    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["strategy_selection"]["status"] == "invalid_or_missing_active_strategy"

    record = _record(strategy="ACCUMULATE_RESOURCES")
    record["ppo"]["strategy_decision"]["action_policy_conditioning"] = False
    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["strategy_selection"]["status"] == "active_strategy_not_confirmed_as_action_conditioning"
    assert row["strategy_selection"]["action_policy_conditioning"] is False


def test_strategy_economic_cross_tab_keeps_economic_and_trait_coherence_rewards_distinct():
    records = [
        _record(strategy=name, round_number=index + 3, sequence=index + 7)
        for index, name in enumerate(STRATEGY_CHOICES)
    ]
    audit = build_excess_gold_audit(records)

    assert set(audit["strategy_metrics"]) == set(STRATEGY_CHOICES)
    for name in STRATEGY_CHOICES:
        metrics = audit["strategy_metrics"][name]
        assert metrics["decision_count"] == 1
        assert metrics["valid_selection_count"] == 1
        assert metrics["conditioned_decision_count"] == 1
        assert metrics["economic_reward_mean"] == pytest.approx(0.013)
        assert metrics["strategic_coherence_reward_mean"] == pytest.approx(0.004)

    markdown = format_excess_gold_audit(audit)
    assert "Seleção PPO e comportamento econômico por estratégia" in markdown
    assert "a reward econômica seja condicionada ao rótulo" in markdown
    assert "PRESERVE_WIN_STREAK" in markdown
    assert "ACCUMULATE_RESOURCES" in markdown
    assert "retention_with_confirmed_opportunity" in markdown
    assert "target_level_semantic_feature_delivered" in markdown
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    assert row["future_projection_metadata"]["status"] == "provided"
    assert row["future_projection_policy_status"] == "target_level_semantic_feature_delivered"



def test_loss_streak_is_strategic_context_not_automatic_economic_urgency():
    record = _record(
        gold=40, action="BUY", cost=4, hp=85, loss_streak=3,
        strategy="PRESERVE_LOSS_STREAK",
    )
    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    metrics = audit["strategy_metrics"]["PRESERVE_LOSS_STREAK"]

    assert row["loss_streak"] == 3
    assert row["urgency_evidence"] == []
    assert row["below_interest_cap_spend_status"] == "urgency_not_evidenced"
    assert metrics["loss_streak_context_count"] == 1
    assert metrics["urgency_count"] == 0



def test_strategy_audit_detects_policy_conditioning_id_mismatch():
    record = _record(strategy="ACCUMULATE_RESOURCES")
    record["ppo"]["policy_input"]["hierarchical"]["active_strategy_id"] = 2

    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["strategy_selection"]["status"] == "active_strategy_not_delivered_to_action_policy"
    assert row["strategy_selection"]["active_strategy_id"] == 1
    assert row["strategy_selection"]["policy_active_strategy_id"] == 2
    assert row["delivery"]["strategy_context_status"] == "unavailable"



def test_strategy_economic_assessment_checks_each_posture_against_contextual_evidence():
    records = [
        _record(
            strategy="ACCUMULATE_RESOURCES", gold=150, hp=90,
            buy_legal=False, shop_legal=False, useful_shop_candidate=False,
            xp_legal=False, round_number=3, sequence=7,
        ),
        _record(
            strategy="PRESERVE_WIN_STREAK", gold=45, hp=90, win_streak=3,
            buy_legal=False, shop_legal=False, useful_shop_candidate=False,
            xp_legal=False, round_number=4, sequence=8,
        ),
        _record(
            strategy="PRESERVE_LOSS_STREAK", gold=45, hp=85, loss_streak=3,
            buy_legal=False, shop_legal=False, useful_shop_candidate=False,
            xp_legal=False, round_number=5, sequence=9,
        ),
        _record(
            strategy="EMERGENCY_INVESTMENT", gold=45, hp=30,
            action="BUY", cost=5, round_number=6, sequence=10,
        ),
        _record(
            strategy="STABILIZE_BOARD", gold=80, hp=70,
            action="BUY", cost=5, board_power=0.45, board_power_after=0.7,
            round_number=7, sequence=11,
        ),
    ]
    audit = build_excess_gold_audit(records)
    rows = audit["by_match_player"]["match-a:player-0"]["decisions"]

    assert rows[0]["strategy_economic_assessment"]["status"] == "consistent_resource_preservation"
    assert rows[1]["strategy_economic_assessment"]["status"] == "consistent_win_streak_preservation"
    assert rows[2]["strategy_economic_assessment"]["status"] == "consistent_controlled_loss_preservation"
    assert rows[3]["strategy_economic_assessment"]["status"] == "supported_emergency_investment"
    assert rows[4]["strategy_economic_assessment"]["status"] == "supported_board_stabilization"


def test_accumulation_with_an_actionable_unspent_shop_opportunity_is_flagged_for_review():
    record = _record(
        strategy="ACCUMULATE_RESOURCES", gold=150, hp=90,
        action="PASS", buy_legal=True, shop_legal=True,
        useful_shop_candidate=True, xp_legal=False,
    )
    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["strategy_economic_assessment"]["status"] == "retention_with_confirmed_opportunity"
    assert row["strategy_economic_assessment"]["evidence"] == ["actionable_opportunity_not_taken"]



def test_accumulation_investment_is_inconclusive_when_target_level_evidence_is_missing():
    record = _record(
        strategy="ACCUMULATE_RESOURCES", gold=150, hp=90,
        action="BUY_XP", cost=5, buy_legal=False, shop_legal=False,
        useful_shop_candidate=False, xp_legal=True,
    )
    record["ppo"]["composition_plan"]["policy_delivery"][
        "target_level_in_semantic_encoder"
    ] = False

    audit = build_excess_gold_audit([record])
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["strategy_economic_assessment"]["status"] == "investment_opportunity_evidence_incomplete"


def test_strategy_context_reconciliation_matches_same_decision_native_facts_and_scores():
    record = _record(
        strategy="PRESERVE_WIN_STREAK", hp=35, win_streak=0, loss_streak=4,
    )
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    reconciliation = row["strategy_context_reconciliation"]

    assert reconciliation["status"] == "consistent"
    assert reconciliation["identity_status"] == "complete"
    assert reconciliation["native_fact_source"] == "native_player_state_same_policy_context"
    assert reconciliation["facts"]["hp"]["semantic_value"] == pytest.approx(0.35)
    assert reconciliation["facts"]["win_streak"]["native_value"] == 0
    assert reconciliation["facts"]["loss_streak"]["native_value"] == 4
    head = reconciliation["strategy_head"]
    assert head["status"] == "validated"
    assert head["head_input_status"] == "complete"
    assert head["selected_minus_best_legal_logit"] == pytest.approx(-0.6)
    assert head["mask"] == [True] * len(STRATEGY_CHOICES)
    assert "not_probability" in head["margin_semantics"]


def test_strategy_context_reconciliation_distinguishes_projection_contradiction():
    record = _record(hp=70, win_streak=0, loss_streak=0)
    record["ppo"]["policy_input"]["semantic_state"]["numeric"][0] = 0.12
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    reconciliation = row["strategy_context_reconciliation"]

    assert reconciliation["status"] == "contradiction_confirmed"
    assert reconciliation["mismatched_facts"] == ["hp"]


def test_strategy_context_reconciliation_marks_identity_mismatch_as_stale():
    record = _record()
    record["ppo"]["strategy_decision"]["head_identity"]["player_decision_sequence"] = 99
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["strategy_context_reconciliation"]["status"] == "stale"
    assert "player_decision_sequence" in row["strategy_context_reconciliation"]["identity_mismatches"]


def test_strategy_context_reconciliation_separates_missing_and_invalid_semantic_context():
    missing = _record()
    missing["ppo"]["semantic_input"]["valid"] = False
    invalid = _record(sequence=8)
    invalid["ppo"]["policy_input"]["semantic_state"]["numeric"][8] = float("nan")
    audit = build_excess_gold_audit({"records": [missing, invalid]})
    rows = audit["by_match_player"]["match-a:player-0"]["decisions"]

    assert rows[0]["strategy_context_reconciliation"]["status"] == "invalid"
    assert rows[1]["strategy_context_reconciliation"]["status"] == "invalid"


def test_strategy_context_reconciliation_reports_missing_context_when_head_identity_absent():
    record = _record()
    record["ppo"]["strategy_decision"].pop("head_identity")
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["strategy_context_reconciliation"]["status"] == "context_missing"


def test_excess_gold_report_includes_strategy_fact_and_logit_reconciliation():
    record = _record(strategy="PRESERVE_WIN_STREAK", hp=35, win_streak=0, loss_streak=4)
    audit = build_excess_gold_audit({"records": [record]})
    report = format_excess_gold_audit(audit)

    assert "Reconciliação da estratégia ativa com fatos entregues à policy" in report
    assert "Margem selecionado−melhor legal" in report
    assert "loss_streak_ge_2" in report
    assert "não significa que a estratégia escolhida era economicamente adequada" in report
    assert "logit_score_difference_not_probability_or_causal_attribution" in report or (
        "não é atribuição causal" in report
    )


def test_strategy_context_reconciliation_keeps_missing_native_fact_inconclusive():
    record = _record()
    record["ppo"]["economy_context"].pop("win_streak")
    record["ppo"]["state_before"].pop("win_streak")
    record["ppo"]["strategy_context_native_facts"].pop("win_streak")
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]

    assert row["strategy_context_reconciliation"]["status"] == "context_missing"
    assert "win_streak" in row["strategy_context_reconciliation"]["missing_facts"]


def test_strategy_audit_distinguishes_inactive_win_streak_from_missing_fact():
    inactive = _record(strategy="PRESERVE_WIN_STREAK", win_streak=0)
    missing = _record(strategy="PRESERVE_WIN_STREAK", win_streak=0, sequence=8)
    missing["ppo"]["economy_context"].pop("win_streak")
    missing["ppo"]["state_before"].pop("win_streak")
    missing["ppo"]["strategy_context_native_facts"].pop("win_streak")
    audit = build_excess_gold_audit([inactive, missing])
    rows = audit["by_match_player"]["match-a:player-0"]["decisions"]

    assert rows[0]["strategy_economic_assessment"]["status"] == "win_streak_not_active"
    assert rows[1]["strategy_economic_assessment"]["status"] == "win_streak_context_unavailable"


def test_emergency_assessment_separates_noncritical_hp_from_missing_hp():
    noncritical = _record(strategy="EMERGENCY_INVESTMENT", hp=70, action="BUY")
    missing = _record(strategy="EMERGENCY_INVESTMENT", hp=70, action="BUY", sequence=8)
    missing["ppo"]["state_before"].pop("hp")
    missing["ppo"]["strategy_context_native_facts"].pop("hp")
    audit = build_excess_gold_audit([noncritical, missing])
    rows = audit["by_match_player"]["match-a:player-0"]["decisions"]

    assert rows[0]["strategy_economic_assessment"]["status"] == "emergency_context_not_established"
    assert rows[0]["strategy_economic_assessment"]["evidence"] == ["hp_above_critical_threshold"]
    assert rows[1]["strategy_economic_assessment"]["status"] == "emergency_context_unavailable"


def test_loss_streak_assessment_distinguishes_inactive_streak_from_missing_fact():
    inactive = _record(strategy="PRESERVE_LOSS_STREAK", loss_streak=0)
    missing = _record(strategy="PRESERVE_LOSS_STREAK", loss_streak=0, sequence=8)
    missing["ppo"]["economy_context"].pop("loss_streak")
    missing["ppo"]["state_before"].pop("loss_streak")
    missing["ppo"]["strategy_context_native_facts"].pop("loss_streak")
    audit = build_excess_gold_audit([inactive, missing])
    rows = audit["by_match_player"]["match-a:player-0"]["decisions"]

    assert rows[0]["strategy_economic_assessment"]["status"] == "loss_streak_not_active"
    assert rows[1]["strategy_economic_assessment"]["status"] == "loss_streak_context_unavailable"


def test_strategy_context_reconciliation_rejects_native_snapshot_identity_mismatch():
    record = _record()
    record["ppo"]["strategy_context_native_facts"]["identity"]["player_decision_sequence"] = 99
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    reconciliation = row["strategy_context_reconciliation"]

    assert reconciliation["status"] == "stale"
    assert "native_player_decision_sequence" in reconciliation["identity_mismatches"]
    assert "native_head_player_decision_sequence" in reconciliation["identity_mismatches"]
    assert reconciliation["native_fact_source"] == "native_player_state_same_policy_context"


def test_retained_strategy_does_not_require_new_boundary_logits_or_head_input():
    record = _record()
    strategy = record["ppo"]["strategy_decision"]
    strategy.update({
        "boundary": False,
        "sampled_strategy_id": None,
        "sampled_strategy": None,
        "strategy_logits": None,
        "strategy_pre_mask_logits": None,
        "strategy_probabilities": None,
        "strategy_mask": None,
        "strategy_head_input": None,
        "strategy_recurrent_features": None,
    })
    audit = build_excess_gold_audit({"records": [record]})
    row = audit["by_match_player"]["match-a:player-0"]["decisions"][0]
    head = row["strategy_context_reconciliation"]["strategy_head"]

    assert head["status"] == "not_a_new_boundary"
    assert head["head_input_status"] == "not_a_new_boundary"
