"""Read-only audit of future-plan evidence delivered to the PPO policy.

This module is intentionally called by audit/report generation only. It does not
participate in semantic projection, policy inference, rollout, rewards or training.
"""
from __future__ import annotations

import math
from collections import Counter
from collections.abc import Mapping
from typing import Any

SEMANTIC_STATE_CONTRACT_ID = "tft.ppo.semantic-native-state.v9"
STRATEGIC_OWNER_CONTRACT_ID = "tft.strategic-owner-observation"
STRATEGIC_OWNER_CONTRACT_VERSION = 4
TARGET_LEVEL_VALID_OFFSET = 70
TARGET_LEVEL_VALUE_OFFSET = 71
TARGET_LEVEL_NORMALIZER = 10.0
TARGET_LEVEL_EVIDENCE_ALL_FIELDS_MASK = 2047
GLOBAL_FEATURE_COUNT = 72
SEMANTIC_NUMERIC_DIM = 7960


def _finite_number(value: Any) -> bool:
    return (
        not isinstance(value, bool)
        and isinstance(value, (int, float))
        and math.isfinite(float(value))
    )


def _status_counts(fields: Mapping[str, Mapping[str, Any]]) -> dict[str, int]:
    counts = Counter(str(item.get("status", "invalid")) for item in fields.values())
    return dict(sorted(counts.items()))


def audit_future_projection_delivery(projection: Mapping[str, Any]) -> dict[str, Any]:
    """Reconcile native target-level provenance with the actual v9 PPO carrier.

    The function expects one player-row projection (identity + 1-D numeric
    vector), not a lobby batch. It never repairs missing or mismatched evidence.
    """
    if not isinstance(projection, Mapping):
        raise TypeError("future projection audit requires a semantic projection mapping")

    identity = projection.get("identity")
    numeric = projection.get("numeric")
    if not isinstance(identity, Mapping):
        identity = {}
    if hasattr(numeric, "tolist"):
        numeric = numeric.tolist()
    if not isinstance(numeric, (list, tuple)) or len(numeric) != SEMANTIC_NUMERIC_DIM:
        numeric = None

    provenance = identity.get("strategic_owner_provenance")
    if not isinstance(provenance, Mapping):
        provenance = {}

    def record(status: str, *, consumed: bool = False, reason: str | None = None,
               source: str | None = None, consumer: str | None = None) -> dict[str, Any]:
        result = {"status": status, "consumed_by_policy": bool(consumed)}
        if reason:
            result["reason"] = reason
        if source:
            result["source"] = source
        if consumer:
            result["consumer"] = consumer
        return result

    required_identity = (
        "engine_instance_id", "episode_id", "decision_sequence",
        "player_decision_sequence", "player_id", "round",
    )
    missing_identity = [key for key in required_identity if identity.get(key) is None]
    logical_identity = {
        key: identity.get(key)
        for key in (*required_identity, "lobby_index")
    }
    logical_identity["strategic_context_sequence"] = provenance.get(
        "strategic_context_sequence"
    )
    logical_identity["wall_clock_timestamp"] = None

    contract_ok = (
        provenance.get("contract_id") == STRATEGIC_OWNER_CONTRACT_ID
        and provenance.get("contract_version") == STRATEGIC_OWNER_CONTRACT_VERSION
    )
    valid = provenance.get("composition_target_level_valid")
    evidence_current = provenance.get("composition_target_level_evidence_current")
    target_level = provenance.get("composition_target_level")
    evidence = provenance.get("composition_target_level_evidence")
    evidence = evidence if isinstance(evidence, Mapping) else None

    invalid_reasons = []
    if missing_identity:
        invalid_reasons.append("missing_decision_identity:" + ",".join(missing_identity))
    if not contract_ok:
        invalid_reasons.append("unsupported_or_missing_strategic_owner_contract")
    if not isinstance(valid, bool):
        invalid_reasons.append("composition_target_level_valid_not_boolean")
    if not isinstance(evidence_current, bool):
        invalid_reasons.append("composition_target_level_evidence_current_not_boolean")
    if isinstance(target_level, bool) or not isinstance(target_level, int):
        invalid_reasons.append("composition_target_level_not_integer")
    elif valid is True and not 1 <= target_level <= 10:
        invalid_reasons.append("composition_target_level_out_of_range")
    elif valid is False and target_level != 0:
        invalid_reasons.append("unavailable_target_level_contains_value")

    if valid is True:
        if not isinstance(provenance.get("active_composition_id"), str) or not provenance.get("active_composition_id"):
            invalid_reasons.append("active_composition_identity_missing")
        if provenance.get("composition_target_level_composition_id") != provenance.get("active_composition_id"):
            invalid_reasons.append("target_level_composition_identity_mismatch")
        if provenance.get("composition_target_level_composition_version") != provenance.get("active_composition_version"):
            invalid_reasons.append("target_level_composition_version_mismatch")
        if not isinstance(provenance.get("composition_target_level_plan_version"), int) or provenance.get("composition_target_level_plan_version", 0) <= 0:
            invalid_reasons.append("target_level_plan_version_missing")
        if not isinstance(provenance.get("composition_target_level_selected_round"), int) or provenance.get("composition_target_level_selected_round", 0) <= 0:
            invalid_reasons.append("target_level_selected_round_missing")
        if not isinstance(provenance.get("composition_target_level_reason"), str) or not provenance.get("composition_target_level_reason"):
            invalid_reasons.append("target_level_reason_missing")
        if provenance.get("composition_target_level_provenance") != "native.composition-target-level.v1":
            invalid_reasons.append("target_level_provenance_mismatch")

    evidence_mask = evidence.get("available_mask") if evidence else None
    if evidence_current is True:
        if evidence is None or evidence_mask != TARGET_LEVEL_EVIDENCE_ALL_FIELDS_MASK:
            invalid_reasons.append("current_target_level_evidence_incomplete")
        elif evidence.get("round") != identity.get("round"):
            invalid_reasons.append("target_level_evidence_round_mismatch")

    carrier_values = None
    if numeric is not None:
        carrier_values = (numeric[TARGET_LEVEL_VALID_OFFSET], numeric[TARGET_LEVEL_VALUE_OFFSET])
        if not all(_finite_number(value) for value in carrier_values):
            invalid_reasons.append("target_level_carrier_non_finite")
    else:
        invalid_reasons.append("semantic_numeric_carrier_missing_or_wrong_dimension")

    feature_valid = valid is True and evidence_current is True
    expected_valid = 1.0 if feature_valid else 0.0
    expected_target = float(target_level) / TARGET_LEVEL_NORMALIZER if feature_valid and isinstance(target_level, int) else 0.0
    if carrier_values is not None and all(_finite_number(value) for value in carrier_values):
        if not math.isclose(float(carrier_values[0]), expected_valid, abs_tol=1e-6, rel_tol=0.0):
            invalid_reasons.append("target_level_validity_carrier_mismatch")
        if not math.isclose(float(carrier_values[1]), expected_target, abs_tol=1e-6, rel_tol=0.0):
            invalid_reasons.append("target_level_value_carrier_mismatch")

    if invalid_reasons:
        plan_status = "invalid"
    elif valid is not True:
        plan_status = "absent"
    elif evidence_current is not True:
        plan_status = "stale"
    else:
        plan_status = "present"

    validity_consumed = (
        carrier_values is not None
        and all(_finite_number(value) for value in carrier_values)
        and math.isclose(float(carrier_values[0]), expected_valid, abs_tol=1e-6, rel_tol=0.0)
    )
    target_consumed = plan_status == "present" and validity_consumed and math.isclose(
        float(carrier_values[1]), expected_target, abs_tol=1e-6, rel_tol=0.0
    )

    fields: dict[str, dict[str, Any]] = {
        "composition_target_level_valid": record(
            "invalid" if invalid_reasons else "present",
            consumed=validity_consumed,
            reason="combined with evidence_current at numeric offset 70",
            source="strategic_owner_snapshot.v4",
            consumer="semantic_encoder.global[70] -> recurrent -> strategy_head",
        ),
        "composition_target_level_evidence_current": record(
            "invalid" if invalid_reasons else ("stale" if evidence_current is False and valid is True else "present"),
            consumed=validity_consumed,
            reason="freshness gate for offsets 70-71",
            source="strategic_owner_snapshot.v4",
            consumer="semantic_encoder.global[70]",
        ),
        "composition_target_level": record(
            plan_status,
            consumed=target_consumed,
            reason=("normalized by /10 at numeric offset 71" if plan_status == "present"
                    else "not encoded as a target value unless plan and evidence are current"),
            source="strategic_owner_snapshot.v4",
            consumer="semantic_encoder.global[71] -> recurrent -> strategy_head",
        ),
        "composition_target_level_evidence": record(
            "invalid" if invalid_reasons else (
                "present" if feature_valid else "stale" if valid is True else "absent"
            ),
            consumed=False,
            reason="validation/provenance gate; raw evidence fields are not separate policy dimensions",
            source="strategic_owner_snapshot.v4",
            consumer="projection_validation_only",
        ),
    }

    opportunity_rows = provenance.get("opportunity_costs")
    if not isinstance(opportunity_rows, list):
        fields["opportunity_costs[].horizon_rounds"] = record(
            "absent", reason="no native opportunity-cost rows", source="strategic_owner_snapshot.v4",
            consumer="viewer_audit_only",
        )
        fields["opportunity_costs[].uncertainty"] = record(
            "absent", reason="no native opportunity-cost rows", source="strategic_owner_snapshot.v4",
            consumer="viewer_audit_only",
        )
    else:
        has_horizon = any(isinstance(row, Mapping) and row.get("horizon_rounds") is not None for row in opportunity_rows)
        has_uncertainty = any(isinstance(row, Mapping) and row.get("uncertainty") is not None for row in opportunity_rows)
        fields["opportunity_costs[].horizon_rounds"] = record(
            "present" if has_horizon else "absent", consumed=False,
            reason="retained in provenance; not an independent semantic PPO feature",
            source="strategic_owner_snapshot.v4", consumer="viewer_audit_only",
        )
        fields["opportunity_costs[].uncertainty"] = record(
            "present" if has_uncertainty else "absent", consumed=False,
            reason="retained in provenance; not an independent semantic PPO feature",
            source="strategic_owner_snapshot.v4", consumer="viewer_audit_only",
        )

    return {
        "audit_contract": {"id": "tft.audit.future-projection-delivery", "version": 1},
        "semantic_contract": {"id": SEMANTIC_STATE_CONTRACT_ID, "version": 9},
        "numeric_dimension": SEMANTIC_NUMERIC_DIM,
        "global_feature_count": GLOBAL_FEATURE_COUNT,
        "target_level_offsets": {
            "validity": TARGET_LEVEL_VALID_OFFSET,
            "normalized_value": TARGET_LEVEL_VALUE_OFFSET,
        },
        "status": plan_status,
        "invalid_reasons": invalid_reasons,
        "logical_identity": logical_identity,
        "freshness": {
            "basis": ["engine_instance_id", "episode_id", "decision_sequence",
                      "player_decision_sequence", "round", "strategic_context_sequence"],
            "wall_clock_timestamp_available": False,
        },
        "fields": fields,
        "status_counts": _status_counts(fields),
        "consumed_field_count": sum(bool(item["consumed_by_policy"]) for item in fields.values()),
        "excluded_consumers": ["Evaluator", "Controller", "reward", "teacher_labels"],
    }
