from action_efficiency import ActionEfficiencyAuditor, summarize_action_efficiency


def _event(player=0, sequence=1, **overrides):
    engine = "engine-a"
    episode = 3
    event = {
        "contract_id": "tft.engine.action-outcome-event",
        "contract_version": 1,
        "engine_instance_id": engine,
        "episode_id": episode,
        "player_id": player,
        "source_player_decision_sequence": sequence,
        "event_id": f"{engine}/episode/{episode}/decision/{sequence}/player/{player}/action",
        "effective_action": [3, 0, 0, 4, 0, 0],
        "mask_permitted": True,
        "preflight_accepted": True,
        "decision_advanced": True,
        "handler_applied": False,
        "execution_status": "no_effect",
        "status_reason": "deployment_not_applied",
        "gold_before": 10,
        "gold_after": 10,
        "xp_before": 0,
        "xp_after": 0,
        "level_before": 4,
        "level_after": 4,
        "affected_unit_uuids": [],
        "item_action_kind": "",
        "catalog_champion_id": -1,
        "item_id": "",
        "first_component_id": "",
        "second_component_id": "",
        "strategic_board_changed": False,
    }
    event.update(overrides)
    return event


def _context(first=None, *, sequence=1):
    rows = [_event(player=i, sequence=sequence) for i in range(8)]
    if first is not None:
        rows[0] = first
    return {
        "engine_instance_id": "engine-a",
        "episode_id": 3,
        "action_outcome_events": rows,
    }


def test_no_effect_is_diagnostic_and_repeated_exact_action_is_counted_across_steps():
    auditor = ActionEfficiencyAuditor()
    first = auditor.observe([_context(_event(sequence=1))])
    second = auditor.observe([_context(_event(sequence=2))])
    assert first["no_effect"] == 1
    assert first["repeated_no_op"] == 0
    assert second["no_effect"] == 1
    assert second["repeated_no_op"] == 1


def test_blocked_action_is_not_classified_as_no_op_or_penalty_candidate():
    blocked = _event(status_reason="anti_loop_blocked", execution_status="no_effect")
    result = summarize_action_efficiency([_context(blocked)])
    assert result["blocked"] == 1
    assert result["no_effect"] == 0
    assert result["repeated_no_op"] == 0


def test_applied_action_with_observable_progress_is_counted_separately():
    applied = _event(
        handler_applied=True, execution_status="applied", status_reason="applied",
        affected_unit_uuids=["unit-123"],
    )
    result = summarize_action_efficiency([_context(applied)])
    assert result["applied"] == 1
    assert result["observable_progress"] == 1
    assert result["applied_without_observable_progress"] == 0


def test_applied_without_immediate_progress_is_not_called_unproductive():
    applied = _event(handler_applied=True, execution_status="applied", status_reason="applied")
    result = summarize_action_efficiency([_context(applied)])
    assert result["applied_without_observable_progress"] == 1
    assert result["no_effect"] == 0


def test_partial_and_pass_are_not_penalized():
    partial = _event(
        execution_status="partial", handler_applied=False,
        affected_unit_uuids=["unit-123"],
    )
    passed = _event(
        player=1, effective_action=[6, 0, 0, 0, 0, 0],
        execution_status="applied", handler_applied=True, status_reason="applied",
    )
    context = _context(partial)
    context["action_outcome_events"][1] = passed
    result = summarize_action_efficiency([context])
    assert result["partial"] == 1
    assert result["neutral_pass"] == 1


def test_misaligned_identity_is_inconclusive():
    bad = _event(event_id="wrong")
    result = summarize_action_efficiency([_context(bad)])
    assert result["inconclusive"] == 1



def test_compact_native_rows_are_classified_without_full_snapshot_materialization():
    class NativeCarrier:
        def __init__(self):
            self.validated = False

        def action_efficiency_rows(self):
            self.validated = True
            rows = []
            for player in range(8):
                rows.append((player, 1, f"engine-a/episode/3/decision/1/player/{player}/action",
                    "no_effect" if player == 0 else "applied", "deployment_not_applied" if player == 0 else "applied",
                    True, True, player != 0, True, (3, 0, 0, 4, 0, 0), -1, "", "", "", "",
                    10, 10, 0, 0, 4, 4, False, False))
            return [("engine-a", 3, rows)]

    carrier = NativeCarrier()
    result = ActionEfficiencyAuditor().observe(carrier)
    assert carrier.validated is True
    assert result["no_effect"] == 1
    assert result["native_carrier_uninspected"] == 0
