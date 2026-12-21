"""Regression tests for per-player TFT logs and SQLite structured evidence."""
import json
import sqlite3

from viewer.player_logs import (
    PlayerJsonLogWriter, _attach_native_board_geometry,
    _reward_audit_for_player, _reward_audit_components,
)
from viewer.sqlite_store import ViewerSQLiteStore
from scripts.audit_viewer_match import audit_economic_actions


def _unit(occupied=False, **overrides):
    value = {"occupied": occupied}
    value.update(overrides)
    return value


def _snapshot(with_unit=False):
    public_players = []
    audit_players = []
    for player_id in range(8):
        board = [_unit() for _ in range(28)]
        bench = [_unit() for _ in range(9)]
        shop = [_unit() for _ in range(5)]
        if with_unit and player_id == 0:
            bench[0] = _unit(
                True, champion_id="TFT_Test_Briar", uuid="briar-1", star=1, cost=1
            )
            shop[0] = _unit(
                True, champion_id="TFT_Test_Briar", uuid="shop-briar", star=1, cost=1
            )
        public_players.append({
            "player_id": player_id, "hp": 100, "gold": 10, "level": 2, "xp": 0,
            "alive": True, "eliminated": False, "wins": 0, "losses": 0,
            "placement": None, "opponent_id": None,
        })
        audit_players.append({
            "player_id": player_id, "gold": 10, "level": 2, "xp": 0,
            "win_streak": 0, "loss_streak": 0,
            "gold_before_interest": 10 if player_id == 0 else 0,
            "interest_if_resolved_now": 1 if player_id == 0 else 0,
            "board_power": 0.0, "synergy_score": 0.0, "positioning_score": 0.0,
            "round_gold": 8 if player_id == 0 else 0,
            "round_base_gold": 5 if player_id == 0 else 0,
            "round_interest": 2 if player_id == 0 else 0,
            "round_streak_gold": 1 if player_id == 0 else 0,
            "round_win_gold": 1 if player_id == 0 else 0,
            "strategy_info": {
                "strategy": 1 if player_id == 0 else 0,
                "strategy_name": "STABILIZE" if player_id == 0 else "ECON",
                "composition_direction": "Space Groove" if player_id == 0 else "",
                "composition_focus": "Teemo" if player_id == 0 else "",
                "composition_locked": player_id == 0,
                "composition_strength": 3.25 if player_id == 0 else 0.0,
                "composition_candidate_direction": "",
                "composition_candidate_strength": 0.0,
                "composition_candidate_streak": 0,
                "previous_composition_direction": "",
                "previous_composition_strength": 0.0,
                "composition_direction_change_was_locked": False,
                "composition_direction_change_round": 0,
                "composition_direction_change_focus_weight": 0.0,
                "composition_direction_change_reason": "initial",
                "composition_direction_change_count": 0,
                "composition_focus_weights": {"Space Groove": 2.5, "Prankster": 1.2} if player_id == 0 else {},
                "confidence": 0.75 if player_id == 0 else 0.0,
                "reason": "composition fit" if player_id == 0 else "",
                "core_units": ["TFT_Test_Briar"] if player_id == 0 else [],
                "core_traits": ["Space Groove"] if player_id == 0 else [],
                "planned_units": ["TFT_Test_Briar", "TFT_Test_Teemo", "TFT_Test_Tank"] if player_id == 0 else [],
                "planned_unit_ids": [101, 202, 303] if player_id == 0 else [],
                "planned_traits": ["Space Groove", "Prankster"] if player_id == 0 else [],
                "planned_main_carry_id": 202 if player_id == 0 else -1,
                "planned_composition_score": 17.5 if player_id == 0 else 0.0,
                "planned_acquisition_notes": ["TFT_Test_Teemo (cost=1, chance_now~6%, chance_horizon~6%, hard_to_find)"] if player_id == 0 else [],
                "active_traits": {"Space Groove": 2} if player_id == 0 else {},
                "strategy_scores": {"1": 0.8} if player_id == 0 else {},
            },
            "board": board, "bench": bench, "shop": shop,
        })
    return {
        "round": 1, "stage": 1, "finished": False,
        "players": public_players, "audit_players": audit_players,
        "ranking": [], "winner_id": None,
    }


def _empty_info(events=None):
    return {
        "events": list(events or []),
        "action_rewards": [0.05] * 8,
        "combat_rewards": [0.0] * 8,
        "placement_rewards": [0.0] * 8,
    }


def test_writes_only_tft_logs_per_player_and_keeps_structured_diagnostics_in_memory(tmp_path):
    catalog = tmp_path / "units.json"
    catalog.write_text(json.dumps([{
        "apiName": "TFT_Test_Briar",
        "characterName": "TFT_Test_Briar",
        "name": "Briar",
        "cost": 1,
        "role": 0,
        "role_name": "tank",
        "traits": ["TestTrait"],
        "combat_profile": {"role": 0, "role_name": "tank"},
    }]), encoding="utf-8")

    before = _snapshot(with_unit=True)
    # The native semantic contract may leave this optional diagnostic unavailable
    # for players without a legacy StrategyInfo projection.
    for player_id in range(1, 8):
        before["audit_players"][player_id]["strategy_info"]["composition_direction_change_count"] = None
    after = json.loads(json.dumps(before))
    after["audit_players"][0]["board"][0] = after["audit_players"][0]["bench"][0]
    after["audit_players"][0]["bench"][0] = _unit()
    after["audit_players"][0]["board_power"] = 2.0
    after["audit_players"][0]["synergy_score"] = 1.0
    after["audit_players"][0]["positioning_score"] = 0.25
    # The native audit snapshot attributes combat events to persistent unit UUIDs.
    after["audit_players"][0]["board"][0]["uuid"] = "unit-briar-uuid"
    # The engine step also resolves +5 income after this zero-cost move.
    after["players"][0]["gold"] = 15
    after["audit_players"][0]["gold"] = 15
    # Simulate a real strategy recomputation after the board changes.
    after["audit_players"][0]["strategy_info"]["composition_direction"] = "Prankster"
    after["audit_players"][0]["strategy_info"]["composition_focus"] = "Briar"
    after["audit_players"][0]["strategy_info"]["composition_locked"] = False
    after["audit_players"][0]["strategy_info"]["composition_strength"] = 2.0
    after["audit_players"][0]["strategy_info"]["previous_composition_direction"] = "Space Groove"
    after["audit_players"][0]["strategy_info"]["previous_composition_strength"] = 3.25
    after["audit_players"][0]["strategy_info"]["composition_direction_change_was_locked"] = True
    after["audit_players"][0]["strategy_info"]["composition_direction_change_round"] = 4
    after["audit_players"][0]["strategy_info"]["composition_direction_change_focus_weight"] = 1.4
    after["audit_players"][0]["strategy_info"]["composition_direction_change_reason"] = "persistent_superior_candidate"
    after["audit_players"][0]["strategy_info"]["composition_direction_change_count"] = 1
    after["audit_players"][0]["strategy_info"]["reason"] = "board fit changed"
    # Only player 1 gets the unit; other players' state remains independent.
    actions = [[3, 0, 0, 0, 0, 0] for _ in range(8)]

    store = ViewerSQLiteStore(tmp_path / "match-test" / "viewer_session.sqlite3", match_id="match-test")
    writer = PlayerJsonLogWriter(
        tmp_path / "match-test",
        match_id="match-test",
        checkpoint_sha256="abc123",
        seed=42,
        deterministic=True,
        catalog_path=catalog,
        initial_snapshot=before,
        sqlite_store=store,
    )
    writer.record_step(
        before=before,
        after=after,
        actions=actions,
        diagnostics=[
            {
                "action_name": "MOVE_BENCH", "value_estimate": 0.3,
                "decision_sequence": 101, "player_decision_sequence": 11,
                "engine_match_id": 7, "composition_id": "comp-a",
                "composition_version": 3,
            } if player_id == 0 else {"action_name": "MOVE_BENCH", "value_estimate": 0.3}
            for player_id in range(8)
        ],
        rewards=[0.05] * 8,
        info=_empty_info(events=["ECONOMIC_ACTION player 0 action_cost=0 sale_proceeds=0 gold_before=10 gold_after=10 interest_before=1 interest_after=1 level_before=2 level_after=2 xp_before=0 xp_after=0"]),
        step=1,
        finished=False,
    )

    # End the round on the next batch, as the eight-seat native engine does.
    pass_actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
    round_info = _empty_info(["ROUND_RESOLVED"])
    round_info["audit_snapshot"] = {
        "combat_sequence": 9,
        "combat_damage_events": [{
            "combat_sequence": 9, "source_player_id": 0, "target_player_id": 1,
            "source_unit_uuid": "unit-briar-uuid", "target_unit_uuid": "enemy-unit-uuid",
            "raw_damage": 140.0, "final_damage": 123.5,
            "critical": True, "ability_damage": True,
        }],
        "combat_damage_events_truncated": False,
        "combat_attack_events": [],
        "combat_attack_events_truncated": False,
        "combat_death_events": [],
        "combat_death_events_truncated": False,
    }
    writer.record_step(
        before=after,
        after=after,
        actions=pass_actions,
        diagnostics=[{"action_name": "PASS"} for _ in range(8)],
        rewards=[0.0] * 8,
        info=round_info,
        step=2,
        finished=False,
    )
    writer.close()
    store.close()

    output_dir = tmp_path / "match-test"
    paths = sorted(output_dir.glob("player_*_log.tft"))
    assert len(paths) == 8
    assert not list(output_dir.glob("player_*_log.json"))
    assert not list(output_dir.glob("*.jsonl"))
    assert not list(output_dir.glob("*.manifest.json"))
    with sqlite3.connect(output_dir / "viewer_session.sqlite3") as connection:
        player1_events = [
            json.loads(row[0]) for row in connection.execute(
                "SELECT payload_json FROM player_events WHERE player_id = 0 ORDER BY sequence_id"
            )
        ]
    assert any(entry["event_type"] == "action" for entry in player1_events)
    round_entry = next(entry for entry in player1_events if entry["event_type"] == "round_finished")
    combat_evidence = round_entry["payload"]["combat_evidence"]
    assert combat_evidence["damage_event_count"] == 1
    assert combat_evidence["unit_damage_summary"][0]["unit_uuid"] == "unit-briar-uuid"
    assert combat_evidence["unit_damage_summary"][0]["damage_dealt"] == 123.5
    assert combat_evidence["unit_labels"]["unit-briar-uuid"]["champion"] == "TFT_Test_Briar"
    assert not (output_dir / "events.jsonl").exists()

    player1_log_text = (output_dir / "player_1_log.tft").read_text(encoding="utf-8")
    assert "--- INÍCIO DA PARTIDA" in player1_log_text
    assert "MOVE Bench -> Board" in player1_log_text

    # The structured diagnostics are persisted in SQLite and retained in memory
    # for the current Viewer widgets.
    player1 = writer.documents[0]
    assert player1["log_format"] == "tft_player_log"
    assert player1["player_id"] == 0
    assert player1["player_number"] == 1
    assert player1["impact_estimate_formula"].startswith("cost * star * 2.0")

    action_entry = next(item for item in player1["entries"] if item["event_type"] == "action")
    assert "MOVE Bench -> Board" in action_entry["text"]
    assert "Briar (i:2.0)" in action_entry["text"]
    assert action_entry["payload"]["state_after"]["board"][0]["name"] == "Briar"
    assert action_entry["payload"]["player_decision_sequence"] == 11
    assert action_entry["payload"]["decision_sequence"] == 101
    assert action_entry["payload"]["engine_match_id"] == 7
    assert action_entry["payload"]["composition_id"] == "comp-a"
    assert action_entry["payload"]["composition_version"] == 3
    economics = action_entry["payload"]["economic_diagnostics"]
    assert economics["gold_before"] == 10
    assert economics["gold_after"] == 10  # action-time balance, before round income
    assert economics["gold_after_step"] == 15  # later snapshot includes round income
    assert economics["gold_delta"] == 0
    assert economics["board_power_delta"] == 2.0
    assert economics["gold_before_interest"] == 10
    assert economics["interest_if_resolved_before"] == 1
    assert economics["potential_interest_delta"] == 0
    assert economics["engine_synergy_after"] == 1.0
    assert economics["positioning_delta"] == 0.25
    assert economics["reason_code"] == "DEPLOY_BOARD_GAIN"
    assert economics["cost_source"] == "native_action_transition"
    assert economics["action_cost"] == 0
    assert economics["measurable_improvement"] is True
    assert economics["two_star_or_higher_after"] == 0
    assert economics["pairs_before"] == 0
    assert action_entry["payload"]["state_after"]["bench"][0]["occupied"] is False
    assert action_entry["payload"]["state_after"]["strategy_name"] == "STABILIZE"
    assert action_entry["payload"]["state_after"]["comp_direction"] == "Prankster"
    assert action_entry["payload"]["state_after"]["comp_focus"] == "Briar"
    plan_state = action_entry["payload"]["state_after"]
    assert plan_state["planned_units"] == ["TFT_Test_Briar", "TFT_Test_Teemo", "TFT_Test_Tank"]
    assert plan_state["planned_unit_ids"] == [101, 202, 303]
    assert plan_state["planned_traits"] == ["Space Groove", "Prankster"]
    assert plan_state["planned_main_carry_id"] == 202
    assert plan_state["planned_composition_score"] == 17.5
    assert plan_state["planned_acquisition_notes"] == ["TFT_Test_Teemo (cost=1, chance_now~6%, chance_horizon~6%, hard_to_find)"]
    assert "ACQUISITION CHECK:" in action_entry["text"]
    assert "chance_horizon~6%" in action_entry["text"]
    assert plan_state["planner_target_slots"] == 8
    assert plan_state["planner_mode"] == "LEVEL_8_CORE"
    assert "COMPOSITION PLAN [LEVEL_8_CORE]" in action_entry["text"]
    assert "TFT_Test_Teemo" in action_entry["text"]
    assert "level 1-8 targets the same 8-unit core" in action_entry["text"]
    assert plan_state["composition_locked"] is False
    assert action_entry["payload"]["state_after"]["composition_strength"] == 2.0
    comp_diag = action_entry["payload"]["composition_diagnostics"]
    assert comp_diag["direction_changed"] is True
    assert comp_diag["focus_changed"] is True
    assert comp_diag["lock_changed"] is True
    assert comp_diag["before"]["direction"] == "Space Groove"
    assert comp_diag["after"]["direction"] == "Prankster"
    assert comp_diag["after"]["reason"] == "board fit changed"
    assert comp_diag["direction_event"] == {
        "round": 4,
        "from": "Space Groove",
        "to": "Prankster",
        "from_strength": 3.25,
        "to_strength": 2.0,
        "was_locked": True,
        "focus_weight": 1.4,
        "reason": "persistent_superior_candidate",
        "change_count": 1,
    }
    assert comp_diag["candidate_direction"] == ""
    assert comp_diag["after"]["core_units"] == ["TFT_Test_Briar"]
    assert comp_diag["unit_fit"]["unit"] == "Briar"
    assert comp_diag["unit_fit"]["core_unit_match"] is True
    assert comp_diag["unit_fit"]["focus_fit_score"] == 0.0
    assert action_entry["payload"]["state_after"]["composition_focus_weights"]["Space Groove"] == 2.5
    log_text = (tmp_path / "match-test" / "player_1_log.tft").read_text(encoding="utf-8")
    assert "LOCK: OPEN" in log_text
    assert "STRENGTH: 2.00" in log_text
    assert "FOCUS WEIGHTS: Space Groove 2.50, Prankster 1.20" in log_text
    assert "STRATEGY: STABILIZE" in (tmp_path / "match-test" / "player_1_log.tft").read_text(encoding="utf-8")
    assert "COMP DIRECTION: Prankster" in (tmp_path / "match-test" / "player_1_log.tft").read_text(encoding="utf-8")
    assert "COMP BEFORE -> AFTER: dir=Space Groove -> Prankster" in log_text
    assert "foco=Teemo -> Briar" in log_text
    assert "STRATEGY REASON: board fit changed" in log_text
    assert "FIT UNIDADE: Briar | core=SIM | fit=0.00" in log_text
    assert "RENDA PRÓXIMO ROUND: +5 base, +2 juros, +1 sequência, +1 vitória (total: +9)" in (
        tmp_path / "match-test" / "player_1_log.tft"
    ).read_text(encoding="utf-8")
    assert action_entry["payload"]["state_after"]["round_interest"] == 2
    assert action_entry["payload"]["state_after"]["round_total_income"] == 9

    event_types = {entry["event_type"] for entry in player1["entries"]}
    assert {"round_finished", "board_header", "board_view", "bench_header", "bench_view", "shop_view"} <= event_types
    board_text = "".join(entry["text"] for entry in player1["entries"] if entry["event_type"] == "board_view")
    assert "[Bri|T|1*|i:2.0]" in board_text

    # Player 2's structured timeline remains available in memory, but is not persisted.
    player2 = writer.documents[1]
    assert player2["player_id"] == 1
    player2_action = next(item for item in player2["entries"] if item["event_type"] == "action")
    assert "Vazio" in player2_action["text"]
    assert player2_action["payload"]["state_after"]["board"][0]["occupied"] is False
    for player_id in range(1, 8):
        action = next(
            entry for entry in writer.documents[player_id]["entries"]
            if entry["event_type"] == "action"
        )
        assert action["payload"]["composition_diagnostics"]["direction_event"] is None


def _economic_entry(sequence, action, diagnostics, gold, stage=2, round_number=3):
    return {
        "event_type": "action", "sequence_id": sequence, "stage": stage, "round": round_number,
        "payload": {
            "action_name": action,
            "action_reward": 0.0,
            "economic_diagnostics": diagnostics,
            "state_after": {"gold": gold, "board_power": 10.0, "board": [{"occupied": True}]},
        },
    }



def test_repeated_passes_keep_structured_actions_but_deduplicate_text(tmp_path):
    catalog = tmp_path / "units.json"
    catalog.write_text("[]", encoding="utf-8")
    session_dir = tmp_path / "match-pass-audit"
    store = ViewerSQLiteStore(
        session_dir / "viewer_session.sqlite3", match_id="match-pass-audit"
    )
    writer = PlayerJsonLogWriter(
        session_dir,
        match_id="match-pass-audit",
        checkpoint_sha256="abc123",
        seed=42,
        deterministic=True,
        catalog_path=catalog,
        initial_snapshot=_snapshot(),
        sqlite_store=store,
    )
    snapshot = _snapshot()
    actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]

    try:
        for step in (1, 2):
            writer.record_step(
                before=snapshot,
                after=snapshot,
                actions=actions,
                diagnostics=[
                    {
                        "action_name": "PASS", "action": actions[player_id],
                        "decision_sequence": step,
                        "player_decision_sequence": step,
                        "engine_match_id": 77, "episode_id": 77,
                        "engine_instance_id": "engine-pass",
                    }
                    for player_id in range(8)
                ],
                rewards=[0.0] * 8,
                info=_empty_info(),
                step=step,
                finished=False,
            )
        writer.close()
    finally:
        store.close()

    with sqlite3.connect(session_dir / "viewer_session.sqlite3") as connection:
        events = [
            json.loads(row[0]) for row in connection.execute(
                "SELECT payload_json FROM player_events "
                "WHERE player_id = 0 AND event_type = 'action' ORDER BY sequence_id"
            )
        ]

    assert len(events) == 2
    assert [event["payload"]["decision_sequence"] for event in events] == [1, 2]
    assert all(event["payload"]["engine_match_id"] == 77 for event in events)
    assert sum(bool(event["text"]) for event in events) == 1
    text_log = (session_dir / "player_1_log.tft").read_text(encoding="utf-8")
    assert text_log.count("PASSOU TURNO") == 1



def test_economic_action_audit_reports_cost_interest_xp_and_reroll_pass():
    entries = [
        _economic_entry(1, "BUY_XP", {
            "action_cost": 4, "sale_proceeds": 0, "potential_interest_delta": -1,
            "reason_code": "XP_NO_LEVEL_UP", "measurable_improvement": False,
        }, 15),
        _economic_entry(2, "REROLL", {
            "action_cost": 2, "sale_proceeds": 0, "potential_interest_delta": 0,
            "reason_code": "REROLL_NO_IMMEDIATE_BOARD_GAIN", "measurable_improvement": False,
        }, 13),
        _economic_entry(3, "PASS", {
            "action_cost": 0, "sale_proceeds": 0, "potential_interest_delta": 0,
            "reason_code": "PASS_NO_SPEND", "measurable_improvement": False,
        }, 13),
    ]
    report = {}
    audit_economic_actions(entries, "Jogador 1", report)
    metrics = report["economic_action_metrics"]["Jogador 1"]
    assert metrics["actions"] == 3
    assert metrics["gold_spent"] == 6
    assert metrics["potential_interest_lost"] == 1
    assert metrics["xp_without_level_up"] == 1
    assert metrics["rerolls_without_immediate_gain"] == 1
    assert metrics["rerolls_followed_by_pass"] == 1
    assert metrics["final_gold"] == 13
    assert metrics["by_action"]["BUY_XP"]["gold_spent"] == 4
    assert "reward" not in metrics


def test_economic_action_audit_flags_unused_level_up_and_ignores_non_actions():
    entries = [
        {
            "event_type": "round_finished", "payload": {"economic_diagnostics": {"action_cost": 99}},
        },
        _economic_entry(1, "BUY_XP", {
            "action_cost": 4, "sale_proceeds": 0, "potential_interest_delta": 0,
            "reason_code": "XP_LEVEL_UP", "level_after": 3, "measurable_improvement": True,
        }, 0),
        _economic_entry(2, "PASS", {
            "action_cost": 0, "sale_proceeds": 0, "potential_interest_delta": 0,
            "reason_code": "PASS_NO_SPEND", "measurable_improvement": False,
        }, 0),
    ]
    entries[1]["payload"]["state_after"]["board"] = [{"occupied": True}]
    entries[2]["payload"]["state_after"]["board"] = [{"occupied": True}]
    report = {}
    audit_economic_actions(entries, "Jogador 2", report)
    metrics = report["economic_action_metrics"]["Jogador 2"]
    assert metrics["xp_level_up_unused"] == 1
    assert metrics["actions"] == 2



def test_player_log_snapshot_inherits_validated_root_board_geometry():
    state = {"board": [_unit() for _ in range(28)]}
    native_snapshot = {
        "board_geometry_id": "tft.board-grid.rectangular-4x7",
        "board_geometry_version": 1,
        "board_rows": 4,
        "board_columns": 7,
        "board_position_formula": "row=slot/7;column=slot%7",
    }
    _attach_native_board_geometry(state, native_snapshot)
    assert state["native_state_snapshot"] == native_snapshot

    _attach_native_board_geometry(state, {**native_snapshot, "board_columns": 6})
    assert state["native_state_snapshot"] == native_snapshot


def test_player_snapshot_preserves_board_quality_diagnostics():
    writer = PlayerJsonLogWriter.__new__(PlayerJsonLogWriter)
    state = writer._player_snapshot(
        {"positioning_score": 0.2},
        {
            "player_id": 0,
            "board_quality_score": 0.4,
            "board_positional_score": 0.7,
            "board_structural_score": -0.3,
            "board_quality_delta": 0.1,
            "board_exposed_carries": 1,
            "board_frontline_count": 2,
            "board_isolated_frontline_count": 1,
            "board_important_bench_units_unplayed": 2,
        },
    )
    assert state["board_quality_score"] == 0.4
    assert state["board_positional_score"] == 0.7
    assert state["board_structural_score"] == -0.3
    assert state["board_quality_delta"] == 0.1
    assert state["board_exposed_carries"] == 1
    assert state["board_frontline_count"] == 2
    assert state["board_isolated_frontline_count"] == 1
    assert state["board_important_bench_units_unplayed"] == 2



def test_player_snapshot_marks_opgg_composition_source():
    writer = object.__new__(PlayerJsonLogWriter)
    writer._unit_info = lambda unit, slot, location: unit
    audit = {
        "strategy_info": {
            "composition_direction": "Colosso",
            "planned_acquisition_notes": [
                "OPGG_META_CANDIDATE: Colosso flex (score=18.2, native_score=16.9)",
                "OPGG_META_AUDIT: status=selected",
            ],
        },
        "board": [],
        "bench": [],
        "shop": [],
    }
    snapshot = writer._player_snapshot(audit, {"player_id": 0, "level": 6})
    assert snapshot["composition_source"] == "OP.GG"
    assert snapshot["composition_source_name"] == "Colosso flex"

    audit["strategy_info"]["planned_acquisition_notes"] = [
        "OPGG_META_AUDIT: status=candidate_below_native_margin"
    ]
    native_snapshot = writer._player_snapshot(audit, {"player_id": 0, "level": 6})
    assert native_snapshot["composition_source"] == "NATIVE"
    assert native_snapshot["composition_source_name"] == ""




def test_action_log_identity_is_backfilled_only_from_its_exact_native_context():
    from viewer.player_logs import _backfill_decision_identity_from_context

    diagnostic = {
        "action_name": "MOVE_BENCH",
        "decision_sequence": None,
        "engine_match_id": 41,
        "player_decision_sequence": 1,
        "round": 1,
    }
    context = {
        "match_id": "match-exact",
        "engine_match_id": 41,
        "episode_id": 41,
        "engine_instance_id": "engine-exact",
        "decision_sequence": 1,
        "player_decision_sequence": 1,
        "player_id": 0,
        "round": 1,
        "stage": 1,
    }

    result = _backfill_decision_identity_from_context(diagnostic, context)

    assert result["match_id"] == "match-exact"
    assert result["decision_sequence"] == 1
    assert result["engine_instance_id"] == "engine-exact"
    assert result["player_decision_sequence"] == 1
    assert result["engine_match_id"] == 41
    assert result["player_id"] == 0
    assert result["stage"] == 1


def test_action_log_identity_backfill_never_overwrites_or_invents_identity():
    from viewer.player_logs import _backfill_decision_identity_from_context

    diagnostic = {"decision_sequence": 99, "engine_match_id": None}
    context = {"decision_sequence": 1, "engine_match_id": None}

    result = _backfill_decision_identity_from_context(diagnostic, context)

    assert result["decision_sequence"] == 99
    assert result["engine_match_id"] is None
    assert "player_decision_sequence" not in result



def test_new_shadow_snapshot_does_not_fabricate_legacy_strategy_fields():
    snapshot = _snapshot()
    audit = dict(snapshot["audit_players"][0])
    audit.pop("strategy_info", None)
    canonical_shadow = {
        "schema_version": 2,
        "engine_match_id": 77,
        "player_id": 0,
        "round": 3,
        "sequence": 12,
        "composition_id": "native-comp-a",
        "composition_version": 4,
        "stale": False,
        "diagnostics": {
            "composition_decision": {"decision": "KEEP"},
            "lineup_plan": {"selected_board": [{"champion_id": 101}]},
        },
    }
    audit["shadow_composition"] = canonical_shadow
    writer = object.__new__(PlayerJsonLogWriter)

    projected = writer._player_snapshot(audit, snapshot["players"][0])

    assert projected["legacy_strategy_compatibility"]["status"] == "unavailable"
    assert projected["legacy_strategy_compatibility"]["authority"] == (
        "compatibility_only_not_canonical_strategy_state"
    )
    assert projected["strategy_name"] is None
    assert projected["strategy_id"] is None
    assert projected["comp_direction"] is None
    assert projected["composition_locked"] is None
    assert projected["composition_strength"] is None
    assert projected["strategy_confidence"] is None
    assert projected["shadow_composition"] == canonical_shadow


def test_force_flush_rewrites_only_dirty_player_logs(tmp_path):
    from unittest.mock import patch

    catalog = tmp_path / "units.json"
    catalog.write_text("[]", encoding="utf-8")
    store = ViewerSQLiteStore(
        tmp_path / "match-dirty-flush" / "viewer_session.sqlite3",
        match_id="match-dirty-flush",
    )
    writer = PlayerJsonLogWriter(
        tmp_path / "match-dirty-flush",
        match_id="match-dirty-flush",
        checkpoint_sha256="abc123",
        seed=42,
        deterministic=True,
        catalog_path=catalog,
        initial_snapshot=_snapshot(),
        sqlite_store=store,
    )

    try:
        # Simulate one player's new event while the other seven persisted
        # documents remain unchanged.
        writer.documents[0]["entries"].append({
            "player_id": 0,
            "sequence_id": 2,
            "step": 1,
            "text": "new player event",
        })
        writer._dirty.add(0)

        with patch.object(store, "append_player_events", wraps=store.append_player_events) as persist:
            writer.flush(force=True)

            assert persist.call_count == 1
            assert persist.call_args.args[0][0]["player_id"] == 0
            assert "new player event" in writer.paths[0].read_text(encoding="utf-8")

            # A forced flush with no pending changes is a no-op and does not
            # rewrite any historical player timeline or duplicate DB events.
            writer.flush(force=True)
            assert persist.call_count == 1
    finally:
        writer.close()
        store.close()



def test_native_reward_ledger_is_projected_to_the_matching_player_without_lobby_duplication():
    ledger = {
        "contract_id": "tft.ppo.reward-audit.v5",
        "contract_version": 5,
        "engine_instance_id": "engine-a",
        "episode_id": 3,
        "player_rewards": [
            {
                "player_id": player_id,
                "components": {"action": 0.1, "combat": 0.2, "placement": 0.0,
                               "opportunity_cost": 0.003, "acquisition": 0.005,
                               "unit_progression": -0.002, "total": 0.306},
                "economic_contextual_reward": {"total": 0.01},
                "strategic_coherence_reward": {"total": 0.002},
                "opportunity_cost_reward": {"total": 0.003},
                "board_quality_shadow": {"reward": -0.001},
                "action_decision": {"event": {
                    "item_assignment_reward": 0.004,
                    "action_efficiency_reward": -0.002,
                }},
            }
            for player_id in range(8)
        ],
    }

    projected = _reward_audit_for_player(ledger, 3)

    assert projected["contract_id"] == ledger["contract_id"]
    assert projected["player_reward"]["player_id"] == 3
    assert "player_rewards" not in projected
    components = _reward_audit_components(projected["player_reward"])
    assert components == {
        "opportunity_cost": 0.003,
        "economic_contextual": 0.01,
        "strategic_coherence": 0.002,
        "board_quality_shadow": -0.001,
        "item_assignment": 0.004,
        "action_efficiency": -0.002,
        "acquisition": 0.005,
        "unit_progression": -0.002,
    }
