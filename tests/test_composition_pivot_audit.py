from viewer.composition_pivot_audit import audit_composition_pivots
from viewer.composition_diagnostics import audit_diagnostic_records, format_diagnostic_audit


def _record(sequence=1, player=0, round_number=3, source="comp-a", target="comp-b",
            previous_version=2, new_version=3, stale=False):
    return {
        "match_id": 77, "player_id": player, "sequence": sequence,
        "round": round_number, "composition_version": new_version or previous_version,
        "stale": stale, "stale_reason": "snapshot stale" if stale else "",
        "availability_status": "stale" if stale else "available",
        "diagnostics": {
            "composition_decision": {"decision": "PIVOT", "approved": True, "reason": "target superior"},
            "transition_plan": {
                "from": source, "to": target, "expected_active_version": previous_version,
                "shared_unit_ids": [10], "bridge_unit_ids": [11],
                "sell_candidate_unit_ids": [12], "estimated_gold_cost": 8,
                "transition_cost": 0.3, "strategic_advantage": 0.2,
                "confidence_not_probability": 0.7,
            },
            "published_transition": {
                "previous_composition_id": source, "new_composition_id": target,
                "previous_version": previous_version, "new_version": new_version,
                "reason": "proposal_accepted", "removed_unit_ids": [12],
                "added_unit_ids": [20], "shared_unit_ids": [10],
            } if new_version is not None else None,
        },
    }


def test_confirmed_pivot_has_source_destination_identity_and_unit_evidence():
    result = audit_composition_pivots([_record()])
    pivot = result["pivots"][0]
    assert pivot["status"] == "confirmed"
    assert (pivot["source"], pivot["destination"]) == ("comp-a", "comp-b")
    assert pivot["identity"]["valid"] is True
    assert pivot["source_unit_ids"] == [12]
    assert pivot["destination_unit_ids"] == [20]
    assert pivot["shared_unit_ids"] == [10]
    assert pivot["reason"] == "proposal_accepted"


def test_exact_version_linked_reverse_transition_is_flagged_not_criticized():
    forward = _record(sequence=10, source="comp-a", target="comp-b",
                      previous_version=2, new_version=3)
    reverse = _record(sequence=11, round_number=4, source="comp-b", target="comp-a",
                      previous_version=3, new_version=4)
    result = audit_composition_pivots([forward, reverse])
    assert result["pivots"][1]["reversal"] is True
    assert result["pivots"][1]["reversal_of_sequence"] == 10
    assert result["counts"]["reversal"] == 1


def test_stale_pivot_snapshot_is_inconclusive():
    result = audit_composition_pivots([_record(stale=True)])
    assert result["pivots"][0]["status"] == "inconclusive"
    assert result["pivots"][0]["reason"] == "snapshot stale"


def test_missing_source_or_destination_is_inconclusive_not_confirmed():
    result = audit_composition_pivots([_record(source=None)])
    assert result["pivots"][0]["status"] == "inconclusive"
    assert result["pivots"][0]["reason"] == "source_or_destination_missing_or_identical"
    assert result["confirmed_without_endpoints"] == 0


def test_incomplete_decision_identity_is_inconclusive():
    record = _record()
    record.pop("match_id")
    result = audit_composition_pivots([record])
    assert result["pivots"][0]["status"] == "inconclusive"
    assert result["pivots"][0]["reason"] == "decision_identity_incomplete"


def test_version_incompatible_transitions_are_not_called_reversals():
    forward = _record(sequence=10, source="comp-a", target="comp-b",
                      previous_version=2, new_version=3)
    reverse = _record(sequence=11, round_number=4, source="comp-b", target="comp-a",
                      previous_version=8, new_version=9)
    result = audit_composition_pivots([forward, reverse])
    assert result["pivots"][1]["status"] == "confirmed"
    assert result["pivots"][1]["reversal"] is False


def test_unpublished_plan_is_candidate_and_explicit_rejection_is_canceled():
    candidate = _record(new_version=None)
    candidate["diagnostics"]["composition_decision"] = {
        "decision": "PROPOSE", "approved": False, "reason": "awaiting more evidence"
    }
    canceled = _record(sequence=2, new_version=None)
    canceled["diagnostics"]["composition_decision"] = {
        "decision": "REJECT", "approved": False, "reason": "insufficient board evidence"
    }
    result = audit_composition_pivots([candidate, canceled])
    assert result["pivots"][0]["status"] == "candidate"
    assert result["pivots"][1]["status"] == "canceled"


def test_composition_report_includes_pivot_trace_and_supports_one_pass_iterables():
    records = iter([_record()])
    report = audit_diagnostic_records(records)
    rendered = format_diagnostic_audit([], report)
    assert report["pivot_audit"]["counts"]["confirmed"] == 1
    assert "Trilha de pivots de composição" in rendered
    assert "comp-a (v2)" in rendered
    assert "comp-b (v3)" in rendered


def test_pivot_carries_unit_availability_and_explicit_opportunity_cost_without_inference():
    record = _record()
    record["diagnostics"]["transition_plan"]["opportunity_cost"] = 1.25
    record["diagnostics"]["lineup_plan"] = {"target_states": [{
        "champion_id": 20, "availability": "IN_SHOP", "copies_owned": 1,
        "copies_in_shop": 1, "affordable_shop_copies": 1,
        "pool_known": True, "pool_remaining": 7, "owned": True,
        "selected": True, "deferred": False,
    }]}
    record["diagnostics"]["evidence"] = {
        "economy": {"metadata": {"quality": "valid"}},
        "board": {"metadata": {"quality": "stale"}},
        "items": {"metadata": {"quality": "missing"}},
    }
    pivot = audit_composition_pivots([record])["pivots"][0]
    assert pivot["opportunity_cost"] == 1.25
    assert pivot["opportunity_cost_status"] == "available"
    assert pivot["unit_availability"][0]["availability"] == "IN_SHOP"
    assert pivot["unit_availability"][0]["pool_remaining"] == 7
    assert pivot["snapshot_evidence_quality"]["board"]["quality"] == "stale"


def test_missing_opportunity_cost_stays_unavailable_instead_of_being_estimated():
    pivot = audit_composition_pivots([_record()])["pivots"][0]
    assert pivot["opportunity_cost"] is None
    assert pivot["opportunity_cost_status"] == "unavailable"
