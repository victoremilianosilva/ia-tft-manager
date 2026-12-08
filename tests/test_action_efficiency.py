from action_efficiency import ActionEfficiencyAuditor, summarize_action_efficiency


def _event(player=0, sequence=1, **overrides):
    engine = "engine-a"
    episode = 3
    event = {
        "contract_id": "tft.engine.action-outcome-event",
        "contract_version": 1,
        "action_efficiency_contract_id": "tft.ppo.action-efficiency",
        "action_efficiency_contract_version": 1,
        "action_efficiency_evidence_available": False,
        "action_efficiency_prior_repeats": 0,
        "action_efficiency_reward": 0.0,
        "engine_instance_id": engine,
        "episode_id": episode,
        "player_id": player,
        "source_player_decision_sequence": sequence,
        "event_id": f"{engine}/episode/{episode}/decision/{sequence}/player/{player}/action",
        "action_family": "deploy",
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
        "candidate_unit_uuids": [],
        "item_action_kind": "",
        "catalog_champion_id": -1,
        "item_id": "",
        "first_component_id": "",
        "second_component_id": "",
        "strategic_board_changed": False,
    }
    event.update(overrides)
    return event


def _context(first=None, *, sequence=1, delayed=()):
    rows = [_event(player=i, sequence=sequence) for i in range(8)]
    if first is not None:
        rows[0] = first
    return {
        "engine_instance_id": "engine-a",
        "episode_id": 3,
        "action_outcome_events": rows,
        "delayed_consequences": list(delayed),
    }


def _native_row(player, sequence, *, family="deploy", action_type=3, status="applied",
                handler=True, action=(3, 0, 0, 4, 0, 0), candidates=(), affected=(),
                shop_before=("", "", "", "", ""), shop_after=("", "", "", "", ""),
                source_slot=-1, target_slot=-1, source_before="", target_before="",
                source_after="", target_after="", auto_merge=False, item_kind="",
                efficiency_evidence=False, efficiency_prior_repeats=0, efficiency_reward=0.0):
    return (
        player, sequence,
        f"engine-a/episode/3/decision/{sequence}/player/{player}/action",
        family, action_type, status, "applied" if handler else "deployment_not_applied",
        True, True, handler, True, action, -1, candidates, affected,
        item_kind, "", "", "", 10, 10, 0, 0, 4, 4, 0, 0, auto_merge,
        False, shop_before, shop_after, source_slot, target_slot,
        source_before, target_before, source_after, target_after,
        "tft.ppo.action-efficiency", 1, efficiency_evidence,
        efficiency_prior_repeats, efficiency_reward,
    )


def _native_batch(rows, delayed=(), *, history_complete=True):
    return [("engine-a", 3, rows, list(delayed), history_complete)]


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
            rows = [
                _native_row(player, 1, status="no_effect" if player == 0 else "applied",
                            handler=player != 0)
                for player in range(8)
            ]
            return _native_batch(rows)

    carrier = NativeCarrier()
    result = ActionEfficiencyAuditor().observe(carrier)
    assert carrier.validated is True
    assert result["no_effect"] == 1
    assert result["native_carrier_uninspected"] == 0


def test_shop_identity_and_purchase_target_are_diagnostics_not_reward_labels():
    rows = [_native_row(player, 1) for player in range(8)]
    rows[0] = _native_row(
        0, 1, family="purchase", action_type=0, action=(0, 2, 0, 0, 0, 0),
        candidates=("offer-a",), affected=("offer-a",),
    )
    rows[1] = _native_row(
        1, 1, family="reroll", action_type=1, action=(1, 0, 0, 0, 0, 0),
        shop_before=("a", "b", "c", "d", "e"),
        shop_after=("f", "g", "h", "i", "j"),
    )
    result = ActionEfficiencyAuditor().observe(_native_batch(rows))
    assert result["purchase_target_observed"] == 1
    assert result["reroll_shop_changed"] == 1


def test_positioning_reversal_requires_same_unit_and_exact_inverse_slots():
    auditor = ActionEfficiencyAuditor()
    first = [_native_row(player, 1) for player in range(8)]
    first[0] = _native_row(
        0, 1, family="positioning", action_type=4, action=(4, 0, 0, 0, 0, 1),
        source_slot=0, target_slot=1, source_before="unit-a", source_after="",
        target_before="", target_after="unit-a",
    )
    second = [_native_row(player, 2) for player in range(8)]
    second[0] = _native_row(
        0, 2, family="positioning", action_type=4, action=(4, 0, 0, 0, 1, 0),
        source_slot=1, target_slot=0, source_before="unit-a", source_after="",
        target_before="", target_after="unit-a",
    )
    assert auditor.observe(_native_batch(first))["movement_reversal_observed"] == 0
    assert auditor.observe(_native_batch(second))["movement_reversal_observed"] == 1


def test_delayed_consequence_requires_matching_causal_identity_and_is_deduplicated():
    auditor = ActionEfficiencyAuditor()
    action_id = "engine-a/episode/3/decision/1/player/0/action"
    consequence = {
        "event_id": "engine-a/episode/3/temporal/90",
        "causal_event_id": action_id,
        "event_type": "combat_damage",
        "player_id": 0,
        "source_player_decision_sequence": 1,
        "observed_player_decision_sequence": 2,
    }
    rows = [_native_row(player, 1) for player in range(8)]
    first = auditor.observe(_native_batch(rows, [consequence]))
    second = auditor.observe(_native_batch(rows, [consequence]))
    assert first["delayed_consequence_linked"] == 1
    assert second["delayed_consequence_linked"] == 0



def test_delayed_consequence_mismatch_is_only_reported_when_history_is_complete():
    auditor = ActionEfficiencyAuditor()
    consequence = {
        "event_id": "engine-a/episode/3/temporal/91",
        "causal_event_id": "engine-a/episode/3/decision/1/player/0/action",
        "event_type": "combat_attack",
        "player_id": 0,
        "source_player_decision_sequence": 99,
        "observed_player_decision_sequence": 100,
    }
    rows = [_native_row(player, 1) for player in range(8)]
    complete = auditor.observe(_native_batch(rows, [consequence], history_complete=True))
    incomplete = auditor.observe(_native_batch(rows, [dict(consequence, event_id="engine-a/episode/3/temporal/92")],
                                               history_complete=False))
    assert complete["delayed_consequence_unmatched"] == 1
    assert incomplete["delayed_consequence_unmatched"] == 0


def test_item_target_evidence_is_observational_only():
    rows = [_native_row(player, 1) for player in range(8)]
    rows[0] = _native_row(
        0, 1, family="item_action", action_type=8, action=(8, 0, 0, 1, 0, 0),
        affected=("unit-item-target",), item_kind="craft_and_equip",
    )
    result = ActionEfficiencyAuditor().observe(_native_batch(rows))
    assert result["item_target_observed"] == 1
    assert result["no_effect"] == 0



def test_repeated_no_op_signature_distinguishes_different_candidate_units():
    auditor = ActionEfficiencyAuditor()
    first = _event(sequence=1, candidate_unit_uuids=["offer-a"])
    second = _event(sequence=2, candidate_unit_uuids=["offer-b"])
    assert auditor.observe([_context(first)])["repeated_no_op"] == 0
    assert auditor.observe([_context(second)])["repeated_no_op"] == 0



def test_bench_to_board_swap_back_is_detected_by_unit_identity():
    auditor = ActionEfficiencyAuditor()
    first = [_native_row(player, 1) for player in range(8)]
    first[0] = _native_row(
        0, 1, family="deploy", action_type=3, action=(3, 0, 0, 0, 0, 0),
        source_slot=28, target_slot=0, source_before="unit-a", source_after="",
        target_before="", target_after="unit-a",
    )
    second = [_native_row(player, 2) for player in range(8)]
    second[0] = _native_row(
        0, 2, family="deploy", action_type=3, action=(3, 0, 0, 0, 0, 0),
        source_slot=28, target_slot=0, source_before="unit-b", source_after="unit-a",
        target_before="unit-a", target_after="unit-b",
    )
    assert auditor.observe(_native_batch(first))["movement_reversal_observed"] == 0
    assert auditor.observe(_native_batch(second))["movement_reversal_observed"] == 1



def test_compact_native_rows_report_active_bounded_efficiency_penalty():
    rows = [_native_row(player, 1) for player in range(8)]
    rows[0] = _native_row(
        0, 1, family="deploy", action_type=3, status="no_effect", handler=False,
        efficiency_evidence=True, efficiency_prior_repeats=2, efficiency_reward=-0.002,
    )
    counts = ActionEfficiencyAuditor().observe(_native_batch(rows))
    assert counts["active_penalty_count"] == 1
    assert counts["active_penalty_micros"] == 2000



def test_successful_action_breaks_prior_no_effect_repetition_chain():
    auditor = ActionEfficiencyAuditor()
    first = _event(sequence=1)
    second = _event(sequence=2)
    success = _event(
        sequence=3, handler_applied=True, execution_status="applied",
        status_reason="applied", affected_unit_uuids=["unit-a"],
    )
    fourth = _event(sequence=4)
    assert auditor.observe([_context(first)])["repeated_no_op"] == 0
    assert auditor.observe([_context(second)])["repeated_no_op"] == 1
    assert auditor.observe([_context(success)])["applied"] == 1
    assert auditor.observe([_context(fourth)])["repeated_no_op"] == 0


def test_changed_economy_state_breaks_exact_no_effect_signature():
    auditor = ActionEfficiencyAuditor()
    first = _event(sequence=1)
    changed_state = _event(sequence=2, gold_before=11, gold_after=11)
    assert auditor.observe([_context(first)])["repeated_no_op"] == 0
    assert auditor.observe([_context(changed_state)])["repeated_no_op"] == 0



def test_valid_repositioning_is_not_an_action_efficiency_penalty_candidate():
    event = _event(
        sequence=1, action_family="positioning",
        effective_action=[4, 0, 0, 0, 1, 2],
        handler_applied=True, execution_status="applied", status_reason="applied",
        candidate_unit_uuids=["unit-a"], affected_unit_uuids=["unit-a"],
    )
    counts = ActionEfficiencyAuditor().observe([_context(event)])
    assert counts["applied"] == 1
    assert counts["active_penalty_count"] == 0



def test_changed_no_effect_reason_breaks_repetition_chain():
    auditor = ActionEfficiencyAuditor()
    first = _event(sequence=1, status_reason="deployment_not_applied")
    changed_reason = _event(sequence=2, status_reason="target_not_available")
    assert auditor.observe([_context(first)])["repeated_no_op"] == 0
    assert auditor.observe([_context(changed_reason)])["repeated_no_op"] == 0
