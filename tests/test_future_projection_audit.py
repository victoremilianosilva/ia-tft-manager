from future_projection_audit import audit_future_projection_delivery


def _projection(*, valid=True, current=True, target=8, numeric_valid=None,
                numeric_target=None, opportunity_rows=None):
    provenance = {
        "contract_id": "tft.strategic-owner-observation",
        "contract_version": 4,
        "strategic_context_sequence": 91,
        "active_composition_id": "comp-a" if valid else "",
        "active_composition_version": 3 if valid else 0,
        "composition_target_level_valid": valid,
        "composition_target_level_evidence_current": current,
        "composition_target_level_composition_id": "comp-a" if valid else "",
        "composition_target_level": target if valid else 0,
        "composition_target_level_plan_version": 2 if valid else 0,
        "composition_target_level_composition_version": 3 if valid else 0,
        "composition_target_level_selected_round": 9 if valid else 0,
        "composition_target_level_reason": "feasibility" if valid else "",
        "composition_target_level_provenance": "native.composition-target-level.v1" if valid else "",
        "composition_target_level_evidence": {
            "available_mask": 2047,
            "round": 12,
        },
        "opportunity_costs": opportunity_rows or [],
    }
    numeric = [0.0] * 7960
    numeric[70] = float(valid and current) if numeric_valid is None else numeric_valid
    numeric[71] = (target / 10.0 if valid and current else 0.0) if numeric_target is None else numeric_target
    return {
        "identity": {
            "engine_instance_id": "engine-a",
            "episode_id": 4,
            "decision_sequence": 120,
            "player_decision_sequence": 91,
            "player_id": 2,
            "round": 12,
            "lobby_index": 0,
            "strategic_owner_provenance": provenance,
        },
        "numeric": numeric,
    }


def test_current_future_target_level_is_reconciled_to_exact_semantic_offsets():
    report = audit_future_projection_delivery(_projection())
    assert report["status"] == "present"
    assert report["target_level_offsets"] == {"validity": 70, "normalized_value": 71}
    assert report["fields"]["composition_target_level"]["consumed_by_policy"] is True
    assert report["fields"]["composition_target_level_valid"]["consumed_by_policy"] is True
    assert report["logical_identity"]["strategic_context_sequence"] == 91
    assert report["freshness"]["wall_clock_timestamp_available"] is False


def test_explicitly_unavailable_future_plan_is_absent_but_validity_gate_is_consumed():
    report = audit_future_projection_delivery(_projection(
        valid=False, current=False, target=0,
    ))
    assert report["status"] == "absent"
    assert report["fields"]["composition_target_level"]["status"] == "absent"
    assert report["fields"]["composition_target_level_valid"]["consumed_by_policy"] is True
    assert report["fields"]["composition_target_level"]["consumed_by_policy"] is False


def test_stale_future_plan_is_not_delivered_as_a_target_value():
    report = audit_future_projection_delivery(_projection(
        valid=True, current=False, target=8,
    ))
    assert report["status"] == "stale"
    assert report["fields"]["composition_target_level"]["status"] == "stale"
    assert report["fields"]["composition_target_level"]["consumed_by_policy"] is False
    assert report["fields"]["composition_target_level_evidence_current"]["status"] == "stale"


def test_invalid_or_misaligned_target_level_carrier_fails_closed():
    report = audit_future_projection_delivery(_projection(numeric_target=0.7))
    assert report["status"] == "invalid"
    assert "target_level_value_carrier_mismatch" in report["invalid_reasons"]
    assert report["fields"]["composition_target_level"]["consumed_by_policy"] is False


def test_future_metadata_is_audited_but_not_promoted_to_policy_input():
    report = audit_future_projection_delivery(_projection(opportunity_rows=[{
        "horizon_rounds": 3, "uncertainty": 0.2,
        "source": "same_snapshot_competing_alternative.v1",
    }]))
    horizon = report["fields"]["opportunity_costs[].horizon_rounds"]
    uncertainty = report["fields"]["opportunity_costs[].uncertainty"]
    assert horizon["status"] == uncertainty["status"] == "present"
    assert horizon["consumed_by_policy"] is False
    assert uncertainty["consumed_by_policy"] is False
    assert horizon["consumer"] == "viewer_audit_only"


def test_missing_identity_is_invalid_and_never_reconstructed_from_timestamps():
    projection = _projection()
    del projection["identity"]["decision_sequence"]
    report = audit_future_projection_delivery(projection)
    assert report["status"] == "invalid"
    assert "missing_decision_identity:decision_sequence" in report["invalid_reasons"]
    assert report["logical_identity"]["wall_clock_timestamp"] is None


def test_numeric_carrier_dimension_mismatch_is_reported_invalid():
    projection = _projection()
    projection["numeric"] = [0.0] * 72
    report = audit_future_projection_delivery(projection)
    assert report["status"] == "invalid"
    assert "semantic_numeric_carrier_missing_or_wrong_dimension" in report["invalid_reasons"]
