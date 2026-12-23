"""Planner and Economic Controller observability audit.

Consumes the end-to-end trace, never re-runs native producers, and never
promotes shadow recommendations to PPO targets. Semantic-v8 decoding is
performed only after contract, shape, and exact decision identity validation.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from math import isclose
from typing import Any, Iterable

try:
    from semantic_observation import (
        SEMANTIC_STATE_CONTRACT_ID as SEMANTIC_V9_CONTRACT,
        SEMANTIC_NUMERIC_DIM as SEMANTIC_V9_NUMERIC_DIM,
        SEMANTIC_ENTITY_SLOTS as SEMANTIC_V9_ENTITY_SLOTS,
        SEMANTIC_GLOBAL_FEATURES as SEMANTIC_V9_GLOBAL_FEATURES,
        SEMANTIC_ENTITY_FEATURES as SEMANTIC_V9_ENTITY_FEATURES,
    )
except ImportError:
    from ..semantic_observation import (
        SEMANTIC_STATE_CONTRACT_ID as SEMANTIC_V9_CONTRACT,
        SEMANTIC_NUMERIC_DIM as SEMANTIC_V9_NUMERIC_DIM,
        SEMANTIC_ENTITY_SLOTS as SEMANTIC_V9_ENTITY_SLOTS,
        SEMANTIC_GLOBAL_FEATURES as SEMANTIC_V9_GLOBAL_FEATURES,
        SEMANTIC_ENTITY_FEATURES as SEMANTIC_V9_ENTITY_FEATURES,
    )

SEMANTIC_V8_CONTRACT = "tft.ppo.semantic-native-state.v8"
SEMANTIC_V8_NUMERIC_DIM = 7958
SEMANTIC_V8_ENTITY_SLOTS = 42
SEMANTIC_V8_GLOBAL_FEATURES = 70
SEMANTIC_V8_ENTITY_FEATURES = 45

_GLOBAL_FIELDS = {
    "hp": (0, 100.0, "observed"),
    "gold": (5, 200.0, "observed"),
    "level": (6, 10.0, "observed"),
    "xp": (7, 10.0, "observed"),
    "win_streak": (8, 10.0, "observed"),
    "loss_streak": (9, 10.0, "observed"),
    "gold_before_interest": (10, 200.0, "observed"),
    "interest_if_resolved_now": (11, 5.0, "observed"),
    "stage": (15, 7.0, "derived"),
}
_ECONOMIC_FACTS = (
    "hp", "gold", "level", "xp", "xp_to_next", "win_streak",
    "loss_streak", "interest_if_resolved_now", "stage", "projected_next_round_income",
    "estimated_incoming_damage", "elimination_risk", "progression_plan",
    "relative_board_power",
)


def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _list(value: Any) -> list:
    return value if isinstance(value, list) else []


def _iter_records(value: Any):
    if isinstance(value, list):
        return iter(value)
    iterator = getattr(value, "iter_json_items", None)
    if callable(iterator):
        return iterator()
    try:
        return iter(value)
    except TypeError:
        return iter(())


def _value(field: Any) -> Any:
    return field.get("value") if isinstance(field, dict) else None


def _counter_dict(counter: Counter) -> dict:
    return dict(sorted(counter.items(), key=lambda item: str(item[0])))


def _semantic_row(policy_input: dict, identity: dict) -> tuple[dict, dict | None, int | None, str]:
    semantic = _mapping(policy_input.get("semantic_state"))
    if not semantic:
        return semantic, None, None, "semantic_state_missing"
    contract_id = semantic.get("contract_id")
    if contract_id == SEMANTIC_V8_CONTRACT:
        numeric_dim, entity_slots = SEMANTIC_V8_NUMERIC_DIM, SEMANTIC_V8_ENTITY_SLOTS
        global_features, entity_features = SEMANTIC_V8_GLOBAL_FEATURES, SEMANTIC_V8_ENTITY_FEATURES
        contract_version = "v8"
    elif contract_id == SEMANTIC_V9_CONTRACT:
        numeric_dim, entity_slots = SEMANTIC_V9_NUMERIC_DIM, SEMANTIC_V9_ENTITY_SLOTS
        global_features, entity_features = SEMANTIC_V9_GLOBAL_FEATURES, SEMANTIC_V9_ENTITY_FEATURES
        contract_version = "v9"
    else:
        return semantic, None, None, "semantic_contract_incompatible"
    identities = _list(semantic.get("identities"))
    exact = []
    required = ("player_id", "round", "decision_sequence", "player_decision_sequence")
    for index, candidate in enumerate(identities):
        candidate = _mapping(candidate)
        if any(identity.get(key) is None for key in required):
            continue
        if not all(candidate.get(key) == identity.get(key) for key in required):
            continue
        if identity.get("engine_match_id") is not None and candidate.get("episode_id") != identity.get("engine_match_id"):
            continue
        exact.append(index)
    if len(exact) != 1:
        return semantic, None, None, (
            "semantic_identity_ambiguous" if len(exact) > 1
            else "semantic_identity_unmatched"
        )
    index = exact[0]
    numeric_rows = _list(semantic.get("numeric"))
    champion_rows = _list(semantic.get("champion_ids"))
    hashes = _list(semantic.get("hashes"))
    if index >= len(numeric_rows) or index >= len(champion_rows) or index >= len(hashes):
        return semantic, None, index, "semantic_row_missing"
    numeric = _list(numeric_rows[index])
    champions = _list(champion_rows[index])
    digest = hashes[index]
    if len(numeric) != numeric_dim or len(champions) != entity_slots:
        return semantic, None, index, "semantic_shape_incompatible"
    if not isinstance(digest, str) or len(digest) != 64:
        return semantic, None, index, "semantic_hash_missing"
    return semantic, {
        "numeric": numeric, "champion_ids": champions, "hash": digest,
        "contract_version": contract_version, "entity_slots": entity_slots,
        "global_features": global_features, "entity_features": entity_features,
    }, index, "matched"


def _policy_delivery(trace: dict, composition: dict) -> dict:
    identity = _mapping(trace.get("identity"))
    policy_input = _mapping(_mapping(trace.get("ppo")).get("policy_input"))
    semantic, row, row_index, identity_status = _semantic_row(policy_input, identity)
    recommendations_excluded = [
        "strategic_planner.recommended_direction",
        "strategic_planner.composition_decision",
        "economic_controller.economic_posture",
        "strategic_planner.strategic_confidence",
        "economic_controller.economic_confidence",
        "action_evaluator.recommended_action",
    ]
    if row is None:
        return {
            "carrier_status": identity_status,
            "contract_id": semantic.get("contract_id"),
            "contract_hash": semantic.get("contract_hash"),
            "identity_status": identity_status,
            "global_fields": {},
            "unit_features": {},
            "recommendations_excluded": recommendations_excluded,
            "not_delivered_fields": list(_ECONOMIC_FACTS),
        }

    numeric = row["numeric"]
    bridge = _mapping(composition.get("context_bridge"))
    controller_input = _mapping(_mapping(composition.get("economic_controller_decision")).get("input"))
    planner_input = _mapping(_mapping(composition.get("strategic_planner_decision")).get("input_context")).get("planner_context")
    planner_input = _mapping(planner_input)
    delivered = {}
    for name, (index, factor, group) in _GLOBAL_FIELDS.items():
        reference_value = _value(_mapping(bridge.get(group)).get(name))
        reference_source = "context_bridge" if reference_value is not None else None
        if reference_value is None and name in controller_input:
            reference_value = controller_input.get(name)
            reference_source = "economic_controller_input"
        if reference_value is None and name in planner_input:
            reference_value = planner_input.get(name)
            reference_source = "strategic_planner_input"
        if reference_value is None:
            availability = _mapping(controller_input.get("evidence_availability")).get(name)
            status = "source_unavailable" if availability is False else "carrier_field_present_reference_unavailable"
            matches = None
        else:
            try:
                matches = isclose(float(numeric[index]) * factor, float(reference_value), rel_tol=1e-5, abs_tol=1e-4)
                status = "delivered_and_value_matched" if matches else "delivered_value_mismatch"
            except (TypeError, ValueError):
                matches, status = False, "delivered_value_unverifiable"
        decoded_value = float(numeric[index]) * factor
        delta_from_reference = None
        mismatch_classification = None
        if reference_value is not None and status == "delivered_value_mismatch":
            try:
                delta_from_reference = decoded_value - float(reference_value)
            except (TypeError, ValueError):
                delta_from_reference = None
            if name == "stage" and delta_from_reference is not None:
                mismatch_classification = (
                    "adjacent_stage_boundary_lag"
                    if isclose(abs(delta_from_reference), 1.0, rel_tol=0.0, abs_tol=1e-4)
                    else "non_adjacent_stage_value_mismatch"
                )
            else:
                mismatch_classification = "semantic_value_mismatch"
        delivered[name] = {
            "status": status,
            "semantic_index": index,
            "reference_value": reference_value,
            "reference_source": reference_source,
            "semantic_value_normalized": numeric[index],
            "decoded_value": decoded_value,
            "decoded_minus_reference": delta_from_reference,
            "mismatch_classification": mismatch_classification,
            "matches_reference": matches,
            "bridge_value": reference_value if reference_source == "context_bridge" else None,
            "matches_bridge": matches if reference_source == "context_bridge" else None,
        }

    entity_rows = []
    for slot in range(row["entity_slots"]):
        offset = row["global_features"] + slot * row["entity_features"]
        entity_rows.append({
            "slot": slot,
            "champion_id": (row["champion_ids"][slot] - 1) if row["champion_ids"][slot] else None,
            "active_membership": numeric[offset + 6],
            "core_membership": numeric[offset + 7],
            "direction_membership": numeric[offset + 8],
            "pivot_membership": numeric[offset + 9],
            "owned_copies": numeric[offset + 10],
            "copies_toward_next_star": numeric[offset + 11],
            "priority": numeric[offset + 39],
            "intent": numeric[offset + 40],
            "lineup_selected": numeric[offset + 41],
            "lineup_target": numeric[offset + 42],
            "opportunity_cost": numeric[offset + 43],
            "opportunity_cost_available": numeric[offset + 44],
        })
    occupied = [item for item in entity_rows if item["champion_id"] is not None]
    global_flags = {
        "active_composition_valid": numeric[17],
        "direction_valid": numeric[18],
        "pivot_candidate_valid": numeric[19],
        "opportunity_cost_available": numeric[20],
        "planner_outputs_valid": numeric[52],
        "strategic_refresh_failed": numeric[53],
    }
    unit_features = {
        "occupied_entity_count": len(occupied),
        "priority_count": sum(item["priority"] > 0 for item in occupied),
        "intent_count": sum(item["intent"] > 0 for item in occupied),
        "lineup_selected_count": sum(item["lineup_selected"] > 0 for item in occupied),
        "lineup_target_count": sum(item["lineup_target"] > 0 for item in occupied),
        "opportunity_cost_available_count": sum(item["opportunity_cost_available"] > 0 for item in occupied),
        "opportunity_cost_value_count": sum(item["opportunity_cost"] > 0 for item in occupied),
        "membership_flags": {
            "active": sum(item["active_membership"] > 0 for item in occupied),
            "core": sum(item["core_membership"] > 0 for item in occupied),
            "direction": sum(item["direction_membership"] > 0 for item in occupied),
            "pivot": sum(item["pivot_membership"] > 0 for item in occupied),
        },
        "entity_samples": occupied[:12],
    }
    return {
        "carrier_status": "matched",
        "contract_id": semantic.get("contract_id"),
        "contract_hash": semantic.get("contract_hash"),
        "identity_status": identity_status,
        "semantic_row_index": row_index,
        "numeric_dimension": len(numeric),
        "entity_slot_count": len(row["champion_ids"]),
        "global_fields": delivered,
        "global_flags": global_flags,
        "unit_features": unit_features,
        "recommendations_excluded": recommendations_excluded,
        "not_delivered_fields": [
            "xp_to_next", "projected_next_round_income", "estimated_incoming_damage",
            "elimination_risk", "progression_plan", "relative_board_power",
            "raw_board_power", "direction_text_score_and_viability",
            "planner_candidate_scores_and_rejection_reasons",
            "economic_evidence_source_horizon_and_uncertainty",
            "opportunity_cost_source_horizon_and_uncertainty",
        ],
        "semantic_contract_version": row["contract_version"],
        "delivery_contract_note": (
            f"A semantic-{row['contract_version']} carrier match proves delivery at the decision boundary; "
            "it does not prove causal feature weighting inside the neural network."
        ),
    }


def _producer_stage(composition: dict, name: str, payload_present: bool) -> dict:
    lifecycle = _mapping(composition.get("producer_lifecycle"))
    producer = _mapping(lifecycle.get(name))
    if producer:
        return {
            "invoked": producer.get("invoked"),
            "emitted": producer.get("emitted"),
            "status": producer.get("status") or ("available" if payload_present else "not_evaluated"),
            "available": producer.get("available"),
            "quality": producer.get("quality"),
            "reason": producer.get("reason"),
            "evidence_source": "explicit_producer_lifecycle",
        }
    if payload_present:
        return {
            "invoked": True, "emitted": True, "status": "observed_legacy_payload",
            "reason": "payload exists; explicit lifecycle metadata was not recorded",
            "evidence_source": "payload_presence_legacy_inference",
        }
    return {
        "invoked": None, "emitted": False, "status": "not_observable",
        "reason": "no producer payload or explicit invocation marker",
        "evidence_source": "no_execution_evidence",
    }


def _planner_summary(composition: dict) -> dict:
    payload = _mapping(composition.get("strategic_planner_decision"))
    evidence = _mapping(payload.get("evidence"))
    decision = _mapping(payload.get("decision"))
    input_context = _mapping(payload.get("input_context"))
    candidates = _list(decision.get("candidate_diagnostics"))
    accepted = [item for item in candidates if _mapping(item).get("accepted") is True]
    rejection_counts = Counter(
        str(_mapping(item).get("evaluation_reason") or "reason_unavailable")
        for item in candidates if _mapping(item).get("accepted") is not True
    )
    return {
        "payload_present": bool(payload),
        "status": payload.get("status", "not_evaluated" if not payload else "unknown"),
        "evidence_quality": evidence.get("quality"),
        "evidence_reason": evidence.get("quality_reason"),
        "provenance": _list(evidence.get("provenance")),
        "input_context_present": bool(input_context),
        "input_context": input_context,
        "decision": decision,
        "candidate_count": len(candidates),
        "accepted_candidate_count": len(accepted),
        "rejected_candidate_count": len(candidates) - len(accepted),
        "rejection_reason_counts": _counter_dict(rejection_counts),
        "recommendation_state": (
            "not_observable" if not payload else
            payload.get("status") if payload.get("status") in ("insufficient_evidence", "stale", "invalid") else
            "decision_present" if decision.get("composition_decision") is not None else
            "no_candidate_with_reason" if (
                len(candidates) == 0 and
                _mapping(decision.get("candidate_generation")).get("no_candidate_reason") not in (None, "", "not_evaluated")
            ) else "no_recommendation_observed"
        ),
        "commitment_after_evaluation": _mapping(payload.get("commitment_after_evaluation")),
    }


def _controller_summary(composition: dict) -> dict:
    direct = _mapping(composition.get("economic_controller_decision"))
    diagnostics = _mapping(composition.get("diagnostics"))
    evidence = _mapping(_mapping(diagnostics.get("evidence")).get("economy"))
    bridge = _mapping(composition.get("context_bridge"))
    recommended = _mapping(_mapping(bridge.get("recommended")).get("economic_posture"))
    decision = _mapping(direct.get("decision"))
    source = "economic_controller_decision"
    if not direct:
        source = "diagnostics.evidence.economy"
        decision = evidence
    posture = decision.get("posture")
    if posture is None:
        posture = recommended.get("value")
    if isinstance(posture, int):
        posture = {
            0: "ACCUMULATE_RESOURCES", 1: "PRESERVE_WIN_STREAK",
            2: "PRESERVE_LOSS_STREAK", 3: "INVEST_EXPERIENCE",
            4: "ROLL_FOR_UPGRADES", 5: "STABILIZE_BOARD",
            6: "EMERGENCY_INVESTMENT",
        }.get(posture, str(posture))
    missing = decision.get("evidence_missing")
    if not isinstance(missing, list):
        missing = evidence.get("evidence_missing")
    invalid = decision.get("evidence_invalid")
    if not isinstance(invalid, list):
        invalid = evidence.get("evidence_invalid")
    used = decision.get("evidence_used")
    if not isinstance(used, list):
        used = evidence.get("evidence_used")
    evidence_meta = _mapping(evidence.get("metadata"))
    evidence_quality = evidence_meta.get("quality_name")
    input_values = _mapping(direct.get("input"))
    input_availability = _mapping(input_values.get("evidence_availability"))
    usage_telemetry_gaps = []
    if direct and input_availability.get("stage") is False and "stage" in _list(used):
        usage_telemetry_gaps.append(
            "stage_used_without_explicit_availability"
        )
    elif direct and input_availability.get("stage") is True and "stage" not in _list(used):
        usage_telemetry_gaps.append(
            "stage_available_but_not_recorded_in_evidence_used"
        )
    if not direct and not evidence and not recommended:
        status = "not_observable"
    elif recommended.get("quality") == "stale" or evidence_meta.get("quality_name") == "stale":
        status = "stale"
    elif invalid:
        status = "invalid"
    elif posture is not None:
        status = "available"
    elif decision.get("sufficient_evidence") is True:
        status = "no_recommendation"
    elif missing or decision.get("sufficient_evidence") is False:
        status = "insufficient_evidence"
    else:
        status = "not_evaluated"
    return {
        "payload_present": bool(direct or evidence or recommended),
        "direct_decision_payload_present": bool(direct),
        "evidence_source": source,
        "status": status,
        "available": decision.get("sufficient_evidence") is True or status == "available",
        "decision_reason": decision.get("reason"),
        "reason_code": decision.get("reason_code"),
        "posture": posture,
        "posture_quality": recommended.get("quality"),
        "evidence_quality": evidence_quality,
        "posture_origin": recommended.get("origin"),
        "posture_reason": recommended.get("reason"),
        "confidence_not_probability": (
            decision.get("confidence_not_probability")
            if decision.get("confidence_not_probability") is not None
            else _value(_mapping(_mapping(bridge.get("recommended")).get("economic_confidence")))
        ),
        "evidence_used": _list(used),
        "evidence_missing": _list(missing),
        "evidence_invalid": _list(invalid),
        "evidence_usage_gaps": usage_telemetry_gaps,
        "recommendation_state": (
            "not_observable" if not (direct or evidence or recommended) else
            "recommendation_present" if posture is not None else
            "legitimate_no_recommendation" if decision.get("sufficient_evidence") is True else
            "insufficient_or_invalid_evidence" if (missing or invalid or decision.get("sufficient_evidence") is False) else
            "not_evaluated"
        ),
        "input": _mapping(direct.get("input")),
        "input_sources": _mapping(direct.get("input_sources")),
        "combat_provenance": _mapping(direct.get("combat_provenance")),
        "diagnostic_evidence": evidence,
    }


def build_planner_controller_coverage_audit(
    decision_trace_audit: dict,
    composition_report: dict,
    *,
    composition_artifact_found: bool,
    parse_errors: Iterable[Any] = (),
    progress_callback=None,
) -> dict:
    """Build producer -> ContextBridge -> PPO coverage without fuzzy joins."""
    traces = _iter_records(_mapping(decision_trace_audit).get("records"))
    parse_error_items = [str(item) for item in parse_errors]
    try:
        from viewer.integrated_audit import _new_disk_backed_records
    except ImportError:
        from integrated_audit import _new_disk_backed_records
    records = _new_disk_backed_records()
    planner_invocation = Counter()
    controller_invocation = Counter()
    planner_status = Counter()
    controller_status = Counter()
    planner_quality = Counter()
    controller_quality = Counter()
    planner_recommendation_state = Counter()
    controller_recommendation_state = Counter()
    controller_usage_gaps = Counter()
    lifecycle_counts = defaultdict(Counter)
    delivery_counts = Counter()
    by_player = defaultdict(Counter)
    by_round = defaultdict(Counter)
    processed = 0

    for trace in traces:
        processed += 1
        if callable(progress_callback):
            progress_callback(processed)
        trace = _mapping(trace)
        identity = _mapping(trace.get("identity"))
        composition = _mapping(trace.get("composition_evidence"))
        composition_present = bool(composition)
        planner_payload = _mapping(composition.get("strategic_planner_decision"))
        controller_payload = _mapping(composition.get("economic_controller_decision"))
        planner = _planner_summary(composition)
        controller = _controller_summary(composition)
        planner_stage = _producer_stage(composition, "strategic_planner", bool(planner_payload))
        controller_stage = _producer_stage(
            composition, "economic_controller", bool(controller_payload or controller["payload_present"])
        )
        bridge = _mapping(composition.get("context_bridge"))
        bridge_meta = _mapping(bridge.get("metadata"))
        bridge_quality = bridge_meta.get("quality", "not_observable")
        policy_delivery = _policy_delivery(trace, composition) if composition_present else {
            "carrier_status": "composition_record_unmatched",
            "global_fields": {}, "unit_features": {},
            "recommendations_excluded": [], "not_delivered_fields": list(_ECONOMIC_FACTS),
        }
        persistence = {
            "persisted": True if composition_present else (False if not composition_artifact_found else None),
            "parsed": True if composition_present else (False if not composition_artifact_found else None),
            "status": "parsed_from_composition_artifact" if composition_present else (
                "artifact_missing" if not composition_artifact_found else "no_exact_composition_record"
            ),
        }
        if not composition_present and parse_error_items:
            persistence["status"] = "parse_errors_present_record_unattributed"
        for stage in (planner_stage, controller_stage):
            stage["persisted"] = persistence["persisted"]
            stage["parsed"] = persistence["parsed"]
            stage["persistence_status"] = persistence["status"]
        if planner_stage.get("available") is None:
            planner_stage["available"] = planner.get("status") == "available"
        if controller_stage.get("available") is None:
            controller_stage["available"] = controller.get("available", controller.get("status") == "available")
        planner_lifecycle_source = _mapping(
            _mapping(composition.get("producer_lifecycle")).get("strategic_planner")
        )
        controller_lifecycle_source = _mapping(
            _mapping(composition.get("producer_lifecycle")).get("economic_controller")
        )
        planner_quality_value = (
            planner_lifecycle_source.get("quality")
            or planner.get("evidence_quality")
            or planner_stage.get("quality")
        )
        planner_stage["quality"] = planner_quality_value
        planner_stage["reason"] = planner.get("evidence_reason") or planner_stage.get("reason")
        controller_quality_value = (
            controller_lifecycle_source.get("quality")
            or controller.get("evidence_quality")
            or controller.get("posture_quality")
            or controller_stage.get("quality")
        )
        controller_stage["quality"] = controller_quality_value
        controller_stage["reason"] = controller.get("posture_reason") or controller_stage.get("reason")
        bridge_recommended = _mapping(bridge.get("recommended"))
        planner_bridge_recommendation_fields = (
            "strategic_direction", "composition_direction",
            "recommended_direction", "composition_decision",
        )
        planner_stage["consumed_by_context_bridge"] = (
            bool(planner_stage.get("emitted") and any(
                bridge_recommended.get(field) is not None
                for field in planner_bridge_recommendation_fields
            )) if composition_present else None
        )
        controller_stage["consumed_by_context_bridge"] = (
            bool(controller_stage.get("emitted") and (
                bridge_recommended.get("economic_posture") or bridge_recommended.get("economic_confidence")
            )) if composition_present else None
        )
        matched_carrier = policy_delivery.get("carrier_status") == "matched"
        planner_features = _mapping(policy_delivery.get("unit_features"))
        planner_flags = _mapping(policy_delivery.get("global_flags"))
        planner_consumed_fields = []
        if matched_carrier:
            if planner_flags.get("planner_outputs_valid", 0) > 0:
                planner_consumed_fields.append("planner_outputs_valid")
            for field, metric in (
                ("unit_priority", "priority_count"),
                ("unit_intent", "intent_count"),
                ("lineup_selection", "lineup_selected_count"),
                ("lineup_target", "lineup_target_count"),
                ("opportunity_cost_value_and_availability", "opportunity_cost_available_count"),
            ):
                if planner_features.get(metric, 0) > 0:
                    planner_consumed_fields.append(field)
            for field, count in _mapping(planner_features.get("membership_flags")).items():
                if count:
                    planner_consumed_fields.append(field + "_membership")
        # These features are emitted by Composition Intelligence (active
        # composition membership, unit priorities/intents and lineup targets),
        # not by StrategicPlanner's recommended direction/decision.
        planner_stage["composition_features_consumed_by_ppo_fields"] = planner_consumed_fields
        planner_stage["composition_features_consumed_by_ppo"] = (
            bool(planner_consumed_fields) if matched_carrier else None
        )
        planner_stage["recommendation_consumed_by_ppo"] = False if matched_carrier else None
        planner_stage["recommendation_excluded_from_policy_input"] = (
            "strategic_planner.recommended_direction" in
            _list(policy_delivery.get("recommendations_excluded"))
            and "strategic_planner.composition_decision" in
            _list(policy_delivery.get("recommendations_excluded"))
        )
        planner_stage["consumed_by_ppo_fields"] = []
        planner_stage["consumed_by_ppo"] = planner_stage["recommendation_consumed_by_ppo"]

        controller_field_map = {
            "hp": ("hp",),
            "gold": ("gold",),
            "level": ("level",),
            "win_loss_streaks": ("win_streak", "loss_streak"),
            "stage": ("stage",),
        }
        delivered_fields = _mapping(policy_delivery.get("global_fields"))
        controller_consumed_fields = []
        if matched_carrier:
            for evidence_name in controller.get("evidence_used", []):
                for policy_field in controller_field_map.get(evidence_name, ()):
                    if _mapping(delivered_fields.get(policy_field)).get("status") == "delivered_and_value_matched":
                        controller_consumed_fields.append(policy_field)
        controller_stage["consumed_by_ppo_fields"] = controller_consumed_fields
        controller_stage["factual_evidence_consumed_by_ppo"] = (
            bool(controller_stage.get("emitted") and controller_consumed_fields) if matched_carrier else None
        )
        # Economic posture is a shadow recommendation, not a semantic policy input.
        # Do not conflate PPO receiving the facts used to score a posture with receiving
        # or following that posture.
        controller_stage["posture_consumed_by_ppo"] = False if matched_carrier else None
        controller_stage["posture_excluded_from_policy_input"] = (
            "economic_controller.economic_posture" in
            _list(policy_delivery.get("recommendations_excluded"))
        )
        controller_stage["consumed_by_ppo"] = controller_stage["posture_consumed_by_ppo"]
        for stage in (planner_stage, controller_stage):
            stage["consumed"] = (
                None if stage.get("invoked") is None and not composition_present
                else bool(stage.get("consumed_by_context_bridge") or stage.get("consumed_by_ppo"))
            )
        record = {
            "identity": identity or None,
            "composition_record_status": "matched" if composition_present else "unmatched",
            "planner": planner,
            "planner_lifecycle": planner_stage,
            "economic_controller": controller,
            "economic_controller_lifecycle": controller_stage,
            "context_bridge": {
                "present": bool(bridge),
                "quality": bridge_quality,
                "reason": bridge_meta.get("reason"),
                "observed": _mapping(bridge.get("observed")),
                "derived": _mapping(bridge.get("derived")),
                "recommended": _mapping(bridge.get("recommended")),
            },
            "ppo_delivery": policy_delivery,
            "persistence": persistence,
            "evidence_references": _list(trace.get("evidence_references")),
        }
        records.append(record)
        planner_invocation[str(planner_stage.get("invoked"))] += 1
        controller_invocation[str(controller_stage.get("invoked"))] += 1
        planner_status[str(planner.get("status"))] += 1
        controller_status[str(controller.get("status"))] += 1
        planner_quality[str(planner_quality_value or "unknown")] += 1
        controller_quality[str(controller_quality_value or "unknown")] += 1
        planner_recommendation_state[str(planner.get("recommendation_state"))] += 1
        controller_recommendation_state[str(controller.get("recommendation_state"))] += 1
        controller_usage_gaps.update(controller.get("evidence_usage_gaps", []))
        for producer, stage in (
            ("strategic_planner", planner_stage),
            ("economic_controller", controller_stage),
        ):
            for field in ("invoked", "emitted", "persisted", "parsed", "consumed", "available",
                          "consumed_by_ppo", "recommendation_excluded_from_policy_input",
                          "composition_features_consumed_by_ppo",
                          "factual_evidence_consumed_by_ppo", "posture_consumed_by_ppo"):
                lifecycle_counts[producer][field + ":" + str(stage.get(field))] += 1
        delivery_counts[policy_delivery.get("carrier_status", "unknown")] += 1
        for field, details in _mapping(policy_delivery.get("global_fields")).items():
            details = _mapping(details)
            delivery_counts[field + ":" + str(details.get("status"))] += 1
            mismatch_classification = details.get("mismatch_classification")
            if mismatch_classification:
                delivery_counts[field + ":mismatch:" + str(mismatch_classification)] += 1
        player = str(identity.get("player_id", "unknown"))
        round_value = str(identity.get("round", "unknown"))
        by_player[player]["decisions"] += 1
        by_player[player]["planner_available"] += int(planner.get("status") == "available")
        by_player[player]["controller_available"] += int(controller.get("status") == "available")
        by_player[player]["ppo_carrier_matched"] += int(policy_delivery.get("carrier_status") == "matched")
        by_round[round_value]["decisions"] += 1
        by_round[round_value]["planner_available"] += int(planner.get("status") == "available")
        by_round[round_value]["controller_available"] += int(controller.get("status") == "available")

    artifact_record_count = int(_mapping(composition_report).get("record_count", 0))
    return {
        "schema_version": 1,
        "decision_count": processed,
        "composition_artifact": {
            "found": bool(composition_artifact_found),
            "record_count": artifact_record_count,
            "parse_error_count": len(parse_error_items),
            "parse_error_samples": parse_error_items[:10],
        },
        "planner": {
            "status_counts": _counter_dict(planner_status),
            "quality_counts": _counter_dict(planner_quality),
            "recommendation_state_counts": _counter_dict(planner_recommendation_state),
            "invocation_counts": _counter_dict(planner_invocation),
            "lifecycle_counts": _counter_dict(lifecycle_counts["strategic_planner"]),
        },
        "economic_controller": {
            "status_counts": _counter_dict(controller_status),
            "quality_counts": _counter_dict(controller_quality),
            "recommendation_state_counts": _counter_dict(controller_recommendation_state),
            "evidence_usage_gap_counts": _counter_dict(controller_usage_gaps),
            "invocation_counts": _counter_dict(controller_invocation),
            "lifecycle_counts": _counter_dict(lifecycle_counts["economic_controller"]),
        },
        "ppo_delivery_status_counts": _counter_dict(delivery_counts),
        "by_player": {key: _counter_dict(value) for key, value in sorted(by_player.items())},
        "by_round": {key: _counter_dict(value) for key, value in sorted(by_round.items())},
        "limitations": [
            "not_observable não significa não executado; significa que não há payload nem marcador explícito de invocação.",
            "persisted/parsed são confirmados somente quando a composição correspondente foi encontrada no artefato já lido.",
            "erros de parse sem identidade recuperável são contabilizados globalmente e não atribuídos a uma decisão.",
            "um carrier semantic-v8/v9 correspondente prova entrega no limite de decisão, não o peso causal de cada feature na rede.",
            "recomendações de Planner, Controller e Evaluator permanecem excluídas da entrada da PPO.",
        ],
        "records": records,
    }


def format_planner_controller_coverage_audit(audit: dict) -> str:
    planner = _mapping(audit.get("planner"))
    controller = _mapping(audit.get("economic_controller"))
    artifact = _mapping(audit.get("composition_artifact"))
    lines = [
        "# Auditoria de cobertura — Strategic Planner e Economic Controller",
        "",
        f"- Decisões na trilha: **{audit.get('decision_count', 0)}**",
        f"- Artefato de composição encontrado: **{'sim' if artifact.get('found') else 'não'}**",
        f"- Registros de composição parseados: **{artifact.get('record_count', 0)}**",
        f"- Erros de parse: **{artifact.get('parse_error_count', 0)}**",
        "",
        "## Strategic Planner",
        "",
        f"- Status de decisão: {planner.get('status_counts', {})}",
        f"- Qualidade da evidência: {planner.get('quality_counts', {})}",
        f"- Estado da recomendação: {planner.get('recommendation_state_counts', {})}",
        f"- Invocação observável: {planner.get('invocation_counts', {})}",
        f"- Ciclo de observabilidade: {planner.get('lifecycle_counts', {})}",
        "",
        "## Economic Controller",
        "",
        f"- Status de decisão: {controller.get('status_counts', {})}",
        f"- Qualidade da evidência: {controller.get('quality_counts', {})}",
        f"- Estado da recomendação: {controller.get('recommendation_state_counts', {})}",
        f"- Lacunas na telemetria de uso: {controller.get('evidence_usage_gap_counts', {})}",
        f"- Invocação observável: {controller.get('invocation_counts', {})}",
        f"- Ciclo de observabilidade: {controller.get('lifecycle_counts', {})}",
        "",
        "## Entrega para a PPO",
        "",
        f"- Estados do carrier semântico: {audit.get('ppo_delivery_status_counts', {})}",
        f"- Recomendação Strategic Planner → PPO: {_mapping(planner.get('lifecycle_counts')).get('consumed_by_ppo:False', 0)} não entregues diretamente",
        f"- Features Composition Intelligence → PPO: {_mapping(planner.get('lifecycle_counts')).get('composition_features_consumed_by_ppo:True', 0)} decisões com features entregues",
        f"- Postura Economic Controller → PPO: {_mapping(controller.get('lifecycle_counts')).get('posture_consumed_by_ppo:False', 0)} não entregues diretamente",
        f"- Evidências econômicas factuais → PPO: {_mapping(controller.get('lifecycle_counts')).get('factual_evidence_consumed_by_ppo:True', 0)} decisões com fatos entregues",
        "",
        "| Campo factual | Contagem por status de entrega e classificação de divergência |",
        "|---|---|",
    ]
    delivery_counts = _mapping(audit.get("ppo_delivery_status_counts"))
    for field in (
        "hp", "gold", "level", "stage", "xp", "win_streak", "loss_streak",
        "gold_before_interest", "interest_if_resolved_now",
    ):
        field_statuses = {
            key: value for key, value in delivery_counts.items()
            if key.startswith(field + ":")
        }
        lines.append(f"| {field} | {field_statuses} |")
    lines.extend([
        "",
        "Campos não entregues diretamente no semantic-v8/v9 aparecem em cada trilha por decisão; "
        "valores ausentes não são substituídos por zeros.",
        "As recomendações do Planner, Controller e Evaluator não são ações-alvo da PPO. "
        "A auditoria verifica a entrega das evidências factuais e dos recursos semânticos.",
        "",
        "## Decisões rastreáveis",
        "",
    ])
    for index, record in enumerate(_iter_records(audit.get("records"))):
        if index >= 12:
            break
        identity = _mapping(_mapping(record).get("identity"))
        planner_record = _mapping(record.get("planner"))
        controller_record = _mapping(record.get("economic_controller"))
        delivery = _mapping(record.get("ppo_delivery"))
        lines.append(
            f"- Jogador {identity.get('player_id', '?')} / round {identity.get('round', '?')} / "
            f"decisão {identity.get('player_decision_sequence', '?')}: "
            f"Planner {planner_record.get('status')}, Controller "
            f"{controller_record.get('status')}, PPO carrier {delivery.get('carrier_status')}."
        )
    lines.extend(["", "## Limitações e interpretação", ""])
    for limitation in _list(audit.get("limitations")):
        lines.append(f"- {limitation}")
    return "\n".join(lines) + "\n"
