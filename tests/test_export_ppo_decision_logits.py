import csv
import json

from viewer.sqlite_store import ViewerSQLiteStore
from scripts.export_ppo_decision_logits import export


def _session(path):
    store = ViewerSQLiteStore(path, match_id="match-821")
    store.set_metadata({"termination_status": "completed", "finished": True})
    store.append_player_events([
        {
            "player_id": 0,
            "sequence_id": 1,
            "event_type": "action",
            "player_decision_sequence": 1,
            "engine_match_id": 7,
            "decision_sequence": 11,
            "payload": {"action_name": "PASS", "action": [6, 0, 0, 0, 0, 0]},
        },
    ])
    store.append_decision_context([
        {
            "record_type": "policy_decision_context",
            "player_id": 0,
            "player_decision_sequence": 1,
            "engine_match_id": 7,
            "decision_sequence": 11,
            "stage": "4-2",
            "deterministic": True,
            "native_player_state": {"gold": 120, "hp": 18, "level": 6, "xp": 12},
            "policy_input": {"action_masks": [[True, True, True, False, False, True, True]]},
            "policy_output": {
                "action_name": "PASS",
                "action": [6, 0, 0, 0, 0, 0],
                "distributions": [{
                    "head": "type",
                    "logits": [0.1, -0.2, -0.5, 0.0, 0.0, 0.2, 0.8],
                    "probabilities": [0.15, 0.1, 0.08, 0.0, 0.0, 0.2, 0.47],
                    "mask": [True, True, True, False, False, True, True],
                    "selected": 6,
                    "selected_probability": 0.47,
                }],
                "strategy_decision": {
                    "decision_valid": True,
                    "sampled_strategy_id": 2,
                    "sampled_strategy": "EMERGENCY_INVESTMENT",
                    "strategy_log_probability": -0.4,
                    "strategy_entropy": 0.8,
                    "strategy_logits": [0.0, -0.1, 1.4, -0.2, -0.3],
                    "strategy_probabilities": [0.1, 0.1, 0.6, 0.1, 0.1],
                    "strategy_mask": [True, True, True, True, True],
                    "strategy_pre_mask_logits": [0.0, -0.1, 1.4, -0.2, -0.3],
                    "strategy_head_input_contract": "tft.ppo.strategy-head-input.v1",
                    "strategy_head_input": [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7],
                    "strategy_recurrent_features": [0.1, 0.2],
                    "strategy_previous_id_input": -1,
                    "sampling_status": "sampled_at_boundary",
                    "strategy_context": [0.5, -0.2],
                },
                "neural_trace": {
                    "hierarchical_heads": [{
                        "name": "strategy",
                        "probabilities": [0.1, 0.1, 0.6, 0.1, 0.1],
                        "selected": 2,
                    }],
                },
            },
        },
    ])
    store.append_decision_context([
        {
            "record_type": "policy_decision_context",
            "player_id": 0,
            "player_decision_sequence": 2,
            "engine_match_id": 7,
            "decision_sequence": 12,
            "stage": "4-2",
            "deterministic": True,
            "native_player_state": {"gold": 100, "hp": 30, "level": 6, "xp": 12},
            "policy_input": {"action_masks": [[True, True, True, False, False, True, True]]},
            "policy_output": {
                "action_name": "BUY",
                "action": [0, 0, 0, 0, 0, 0],
                "distributions": [{
                    "head": "type",
                    "logits": [0.2, 0.2, 0.2, 0.0, 0.0, -0.1, 0.3],
                    "probabilities": [0.2, 0.2, 0.2, 0.0, 0.0, 0.1, 0.3],
                    "mask": [True, True, True, False, False, True, True],
                    "selected": 0,
                    "selected_probability": 0.2,
                }],
                "strategy_decision": {
                    "decision_valid": False,
                    "active_strategy_id": 2,
                    "active_strategy": "EMERGENCY_INVESTMENT",
                    "sampling_status": "retained_previous_strategy",
                },
            },
        },
    ])
    store.close()


def test_export_includes_logits_masks_and_exact_event_reconciliation(tmp_path):
    database = tmp_path / "viewer_session.sqlite3"
    _session(database)
    out = tmp_path / "export"

    result = export(database, out, gold_min=50, critical_hp=20)

    assert result["decisions"] == 2
    assert result["filtered"] == 2
    rows = [
        json.loads(line)
        for line in (out / "ppo_decision_logits.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    row = rows[0]
    assert rows[1]["strategy"]["selected_name"] == "EMERGENCY_INVESTMENT"
    assert rows[1]["strategy"]["sampling_status"] == "retained_previous_strategy"
    assert row["action"]["logits"][2] == -0.5
    assert row["action"]["mask"][2] is True
    assert row["strategy"]["selected_name"] == "EMERGENCY_INVESTMENT"
    assert row["strategy"]["evidence_status"] == "complete"
    assert row["strategy"]["logits"][2] == 1.4
    assert row["strategy"]["mask"] == [True, True, True, True, True]
    assert row["strategy"]["pre_mask_logits"][2] == 1.4
    assert row["strategy"]["head_input_contract"] == "tft.ppo.strategy-head-input.v1"
    assert row["strategy"]["head_input"] == [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
    assert row["strategy"]["sampling_status"] == "sampled_at_boundary"
    assert row["strategy"]["provenance_status"] == "complete"
    assert row["executed_action_name"] == "PASS"
    assert row["execution_matches_policy"] is True
    assert row["event_match_count"] == 1

    with (out / "ppo_decision_logits.csv").open(encoding="utf-8-sig", newline="") as handle:
        exported = next(csv.DictReader(handle))
    assert exported["buy_xp_legal"] == "True"
    assert exported["reroll_legal"] == "True"
    assert exported["buy_xp_logit"] == "-0.5"

    report = (out / "ppo_decision_logits.md").read_text(encoding="utf-8")
    assert "matched=1" in report
    assert "strategy logits/masks" in report.lower()
    assert "Strategy boundary → PPO action distribution" in report
    assert "EMERGENCY_INVESTMENT | PASS | 1" in report
    assert "Strategy selection → best legal alternative" in report
    assert "EMERGENCY_INVESTMENT | 1 | 0.600000 | 0.100000 | 0.500000 | 1.400000" in report
    assert "Active strategy → PPO action probabilities" in report
    assert "EMERGENCY_INVESTMENT | BUY | 2 | 0.175000 | 1 | 0.200000" in report
    assert "EMERGENCY_INVESTMENT | PASS | 2 | 0.385000 | 1 | 0.470000" in report
    assert "Exact strategy-head input provenance" in report


def test_export_is_deterministic_for_same_database(tmp_path):
    database = tmp_path / "viewer_session.sqlite3"
    _session(database)
    first = tmp_path / "first"
    second = tmp_path / "second"

    export(database, first, gold_min=50, critical_hp=20)
    export(database, second, gold_min=50, critical_hp=20)

    assert (first / "ppo_decision_logits.jsonl").read_bytes() == (
        second / "ppo_decision_logits.jsonl"
    ).read_bytes()
    assert (first / "ppo_decision_logits.csv").read_bytes() == (
        second / "ppo_decision_logits.csv"
    ).read_bytes()
    assert (first / "ppo_decision_logits.md").read_bytes() == (
        second / "ppo_decision_logits.md"
    ).read_bytes()

 
def test_strategy_selection_integrity_distinguishes_missing_logits_from_invalid_choice(tmp_path):
    database = tmp_path / "viewer_session.sqlite3"
    _session(database)
    out = tmp_path / "export"

    result = export(database, out, gold_min=50, critical_hp=20)
    rows = [
        json.loads(line)
        for line in (out / "ppo_decision_logits.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    assert rows[0]["strategy"]["selection_integrity"] == "catalog_valid_mask_valid"
    assert rows[1]["strategy"]["selection_integrity"] == "catalog_valid_mask_not_persisted"
    assert result["reconciliation"]["strategy_selection_catalog_valid_mask_valid"] == 1
    assert result["reconciliation"]["strategy_selection_catalog_valid_mask_not_persisted"] == 1


def test_strategy_selection_integrity_detects_catalog_mismatch_and_mask_violation():
    from scripts.export_ppo_decision_logits import _strategy_evidence

    mismatch = _strategy_evidence({
        "strategy_decision": {
            "decision_valid": True,
            "sampled_strategy_id": 2,
            "sampled_strategy": "STABILIZE_BOARD",
            "strategy_mask": [True, True, True, True, True],
        },
    })
    assert mismatch["selection_integrity"] == "catalog_name_id_mismatch"

    masked = _strategy_evidence({
        "strategy_decision": {
            "decision_valid": True,
            "sampled_strategy_id": 2,
            "sampled_strategy": "EMERGENCY_INVESTMENT",
            "strategy_mask": [True, True, False, True, True],
        },
    })
    assert masked["selection_integrity"] == "selected_strategy_masked"


def test_strategy_selection_integrity_rejects_out_of_range_and_preserves_missing():
    from scripts.export_ppo_decision_logits import _strategy_evidence

    out_of_range = _strategy_evidence({
        "strategy_decision": {"active_strategy_id": 5, "active_strategy": "UNKNOWN"},
    })
    missing = _strategy_evidence({"strategy_decision": {"decision_valid": False}})
    assert out_of_range["selection_integrity"] == "strategy_id_out_of_range"
    assert missing["selection_integrity"] == "missing_selection"
