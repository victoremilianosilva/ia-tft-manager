from viewer.combat_snapshot_audit import (
    audit_combat_snapshot_records,
    classify_combat_snapshot,
)
from viewer.composition_diagnostics import audit_diagnostic_records, format_diagnostic_audit


def _decision():
    return {
        "player_id": 2,
        "round": 5,
        "diagnostic_identity": {
            "engine_match_id": 42,
            "player_id": 2,
            "round": 5,
            "sequence": 91,
            "engine_instance_id": "engine-a",
        },
    }


def _snapshot(**overrides):
    value = {
        "match_id": 42,
        "player_id": 2,
        "round": 5,
        "engine_decision_sequence": 91,
        "sequence": 90,
        "engine_instance_id": "engine-a",
        "opponent_id": 5,
        "player_hp": 80.0,
        "opponent_hp": 75.0,
        "player_unit_ids": ["p-unit-1"],
        "opponent_unit_ids": ["o-unit-1"],
        "player_roster_complete": True,
        "opponent_roster_complete": True,
    }
    value.update(overrides)
    return value


def test_combat_snapshot_requires_exact_match_player_round_and_decision_identity():
    decision = _decision()
    status, reason, identity = classify_combat_snapshot(_snapshot(), {
        "engine_match_id": 42,
        "player_id": 2,
        "round": 5,
        "decision_sequence": 91,
        "engine_instance_id": "engine-a",
    })
    assert (status, reason) == ("matched", "exact_native_combat_identity")
    assert identity["decision_sequence"] == 91


def test_combat_snapshot_does_not_fall_back_to_temporal_proximity():
    decision = _decision()
    decision["combat_snapshot"] = _snapshot(engine_decision_sequence=90)
    report = audit_combat_snapshot_records([decision])
    assert report["status_counts"] == {"identity_incompatible": 1}
    assert report["reason_counts"] == {"identity_mismatch:decision_sequence": 1}
    assert report["correlation_policy"] == "exact_native_identity_only_no_temporal_proximity_fallback"


def test_explicit_snapshot_sequence_is_checked_as_temporal_identity():
    status, reason, _ = classify_combat_snapshot(_snapshot(snapshot_sequence=88), {
        "engine_match_id": 42,
        "player_id": 2,
        "round": 5,
        "decision_sequence": 91,
        "snapshot_sequence": 89,
    })
    assert status == "identity_incompatible"
    assert reason == "identity_mismatch:snapshot_sequence"


def test_combat_snapshot_missing_stale_invalid_and_incompatible_are_distinct():
    records = [
        _decision(),
        {**_decision(), "combat_snapshot": _snapshot(stale=True, stale_reason="older round")},
        {**_decision(), "combat_snapshot": _snapshot(valid=False, invalid_reason="roster_incomplete")},
        {**_decision(), "combat_snapshot": _snapshot(player_id=3)},
    ]
    report = audit_combat_snapshot_records(records)
    assert report["status_counts"] == {
        "identity_incompatible": 1,
        "invalid": 1,
        "missing": 1,
        "stale": 1,
    }


def test_snapshot_source_and_schema_version_are_reported_without_inference():
    record = _decision()
    record["combat_snapshot"] = _snapshot(
        schema_version=2,
        producer="CombatSnapshotBuilder",
        timestamp_unix_ms=123456,
    )
    report = audit_combat_snapshot_records([record])
    metadata = report["records"][0]["snapshot_metadata"]
    assert metadata == {
        "source": "CombatSnapshotBuilder",
        "schema_version": 2,
        "snapshot_sequence": None,
        "timestamp_unix_ms": 123456,
        "metadata_status": "complete",
    }


def test_lobby_identity_is_checked_when_the_decision_contract_supplies_it():
    status, reason, _ = classify_combat_snapshot(_snapshot(lobby_id="lobby-b"), {
        "engine_match_id": 42,
        "player_id": 2,
        "round": 5,
        "decision_sequence": 91,
        "lobby_id": "lobby-a",
    })
    assert status == "identity_incompatible"
    assert reason == "identity_mismatch:lobby_id"


def test_unit_intents_are_bound_to_snapshot_identity_and_expose_position_coverage():
    record = {
        "schema_version": 3,
        "match_id": "session-a",
        "player_id": 2,
        "round": 5,
        "sequence": 91,
        "player_sequence": 17,
        "composition_id": "comp-a",
        "composition_version": 4,
        "stale": False,
        "availability_status": "available",
        "diagnostics": {
            "unit_intentions": [{
                "champion_id": 44,
                "intent": "UPGRADE",
                "copies_owned": 2,
                "copies_by_star": [0, 2, 0, 0],
                "highest_star": 1,
                "target_star": 2,
                "on_board": True,
                "position": {"row": 2, "column": 3},
            }],
        },
    }
    report = audit_diagnostic_records([record])
    item = report["unique_intents"][0]
    assert item["identity_status"] == "identity_complete"
    assert item["sequence"] == 91
    assert item["position"] == {"row": 2, "column": 3}
    assert item["position_status"] == "available"
    assert item["copies_by_star"] == [0, 2, 0, 0]
    assert report["intent_field_coverage"]["position"] == {"available": 1}
    rendered = format_diagnostic_audit([record], report)
    assert "Cobertura das intenções por unidade" in rendered
    assert "row': 2" in rendered


def test_unit_intent_coverage_preserves_all_primary_intent_classes():
    intents = ["SEEK", "KEEP", "HOLD", "REPLACE", "UPGRADE"]
    record = {
        "match_id": "session-a", "player_id": 0, "round": 7, "sequence": 140,
        "composition_id": "comp-c", "composition_version": 5,
        "diagnostics": {"unit_intentions": [
            {"champion_id": index + 1, "intent": intent, "copies_owned": index + 1}
            for index, intent in enumerate(intents)
        ]},
    }
    report = audit_diagnostic_records([record])
    assert {name: report["intent_counts"][name] for name in intents} == {
        "SEEK": 1, "KEEP": 1, "HOLD": 1, "REPLACE": 1, "UPGRADE": 1,
    }


def test_unit_intents_ingest_native_board_positions():
    record = {
        "match_id": "session-a", "player_id": 1, "round": 6, "sequence": 120,
        "composition_id": "comp-b", "composition_version": 3,
        "diagnostics": {"unit_intentions": [{
            "champion_id": 8, "intent": "KEEP", "on_board": True,
            "board_positions": [
                {"slot": 0, "row": 0, "column": 0, "layout": "row_major_4x7"},
                {"slot": 8, "row": 1, "column": 1, "layout": "row_major_4x7"},
            ],
        }]},
    }
    report = audit_diagnostic_records([record])
    item = report["unique_intents"][0]
    assert item["position_status"] == "available"
    assert item["position"] == [
        {"slot": 0, "row": 0, "column": 0, "layout": "row_major_4x7"},
        {"slot": 8, "row": 1, "column": 1, "layout": "row_major_4x7"},
    ]


def test_unit_intents_keep_missing_position_and_stale_snapshot_explicit():
    record = {
        "schema_version": 3,
        "match_id": "session-a",
        "player_id": 0,
        "round": 4,
        "sequence": 33,
        "composition_id": "comp-a",
        "composition_version": 2,
        "stale": True,
        "stale_reason": "old planner evidence",
        "diagnostics": {
            "unit_intentions": [{
                "champion_id": 12, "intent": "KEEP", "on_board": True,
            }],
        },
    }
    report = audit_diagnostic_records([record])
    item = report["unique_intents"][0]
    assert item["snapshot_status"] == "stale"
    assert item["position"] is None
    assert item["position_status"] == "unavailable"
    assert report["intent_field_coverage"]["snapshot"] == {"stale": 1}
    assert report["intent_field_coverage"]["position"] == {"unavailable": 1}
