from viewer.session_result_reconciliation import build_session_result_reconciliation, format_session_result_reconciliation


def _metrics(alive, eliminated, hp, placement, player_id):
    return {"terminal_alive": alive, "terminal_eliminated": eliminated, "terminal_hp": hp,
        "terminal_placement": placement, "final_placement": placement,
        "terminal_identity": {"player_id": player_id},
        "terminal_capture": {"event_type": "action", "sequence_id": player_id, "step": player_id}}


def test_eight_player_results_reconcile_terminal_state_and_placements():
    metrics = {f"Jogador {i}": _metrics(i == 1, i != 1, 3 if i == 1 else 0, i, i) for i in range(1, 9)}
    audit = build_session_result_reconciliation(metrics, session_metadata={"alive_player_ids": [1]})
    assert audit["status"] == "consistent"
    assert audit["terminal_status_counts"] == {"alive": 1, "eliminated": 7, "unknown": 0, "conflicting": 0}
    assert audit["placements_complete_1_to_8"] is True and audit["issues"] == []
    assert "último state_after observado" in format_session_result_reconciliation(audit)


def test_zero_hp_without_explicit_status_is_unknown():
    audit = build_session_result_reconciliation({"Jogador 1": _metrics(None, None, 0, 1, 1)})
    assert audit["players"][0]["terminal_status"] == "unknown" and audit["status"] == "partial"


def test_duplicate_placements_and_player_identity_are_reported():
    audit = build_session_result_reconciliation({"Jogador 1": _metrics(False, True, 0, 8, 1),
        "Jogador 2": _metrics(False, True, 0, 8, 1)})
    codes = {issue["code"] for issue in audit["issues"]}
    assert "SESSION_PLACEMENT_DUPLICATE" in codes and "SESSION_PLAYER_ID_DUPLICATE" in codes
    assert audit["status"] == "inconsistent"


def test_alive_metadata_is_compared_only_with_explicit_identity():
    audit = build_session_result_reconciliation({"Jogador 1": _metrics(False, True, 0, 1, 42)},
        session_metadata={"alive_player_ids": [42]})
    assert audit["status"] == "inconsistent"
    assert audit["issues"][0]["code"] == "SESSION_ALIVE_PLAYER_ID_MISMATCH"


def test_missing_result_fields_remain_partial_not_zero():
    player = build_session_result_reconciliation({"Jogador 1": {}})["players"][0]
    assert player["terminal_hp"] is None and player["placement"] is None
    assert player["terminal_status"] == "unknown"



def test_eight_explicit_alive_ids_reconcile_at_session_end():
    metrics = {f"Jogador {i + 1}": _metrics(True, False, 32, i + 1, i) for i in range(8)}
    audit = build_session_result_reconciliation(metrics, session_metadata={"alive_player_ids": list(range(8))})
    assert audit["status"] == "consistent"
    assert audit["session_alive_count"] == audit["terminal_alive_count"] == 8
    assert audit["session_alive_player_ids"] == audit["terminal_alive_player_ids"] == list(range(8))
    assert "| Jogador 1 | 0 |" in format_session_result_reconciliation(audit)


def test_eliminations_reconcile_with_single_terminal_winner():
    metrics = {f"Jogador {i + 1}": _metrics(i == 7, i != 7, 32 if i == 7 else 0, i + 1, i) for i in range(8)}
    audit = build_session_result_reconciliation(metrics, session_metadata={"alive_player_ids": [7]})
    assert audit["status"] == "consistent"
    assert audit["session_alive_count"] == audit["terminal_alive_count"] == 1
    assert audit["issues"] == []


def test_eight_session_alive_ids_diverge_from_one_terminal_alive_log():
    metrics = {f"Jogador {i + 1}": _metrics(i == 7, i != 7, 32 if i == 7 else 0, i + 1, i) for i in range(8)}
    audit = build_session_result_reconciliation(metrics, session_metadata={"alive_player_ids": list(range(8))})
    issue = next(issue for issue in audit["issues"] if issue["code"] == "SESSION_ALIVE_COUNT_RECONCILIATION_MISMATCH")
    assert issue["evidence"]["session_alive_count"] == 8
    assert issue["evidence"]["terminal_alive_count"] == 1
    assert issue["evidence"]["session_only_ids"] == list(range(7))
    assert audit["status"] == "inconsistent"


def test_missing_or_duplicate_player_ids_block_consistent_alive_reconciliation():
    missing = {f"Jogador {i + 1}": _metrics(i == 7, i != 7, 32 if i == 7 else 0, i + 1, None if i == 0 else i) for i in range(8)}
    audit_missing = build_session_result_reconciliation(missing, session_metadata={"alive_player_ids": [7]})
    assert audit_missing["status"] == "inconsistent"
    assert "SESSION_ALIVE_ID_MAPPING_INCOMPLETE" in {issue["code"] for issue in audit_missing["issues"]}

    duplicate = {f"Jogador {i + 1}": _metrics(i == 7, i != 7, 32 if i == 7 else 0, i + 1, 7 if i == 0 else i) for i in range(8)}
    audit_duplicate = build_session_result_reconciliation(duplicate, session_metadata={"alive_player_ids": [7]})
    assert audit_duplicate["status"] == "inconsistent"
    assert "SESSION_PLAYER_ID_DUPLICATE" in {issue["code"] for issue in audit_duplicate["issues"]}


def test_duplicate_and_invalid_alive_player_ids_are_reported():
    metrics = {f"Jogador {i + 1}": _metrics(i == 7, i != 7, 32 if i == 7 else 0, i + 1, i) for i in range(8)}
    audit = build_session_result_reconciliation(metrics, session_metadata={"alive_player_ids": [7, 7, "not-an-id"]})
    codes = {issue["code"] for issue in audit["issues"]}
    assert "SESSION_ALIVE_PLAYER_ID_DUPLICATE" in codes
    assert "SESSION_ALIVE_PLAYER_ID_INVALID" in codes
    assert audit["status"] == "inconsistent"
