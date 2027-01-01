#!/usr/bin/env python3
"""Export decision-time PPO logits and masks from a completed Viewer SQLite session.

This is an offline, read-only diagnostic. It does not load a checkpoint, run the
policy, mutate the session database, or add work to training/inference loops.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable, Mapping

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader

from action_contract import ACTION_CONTRACT_PAYLOAD

ACTION_NAMES = {
    int(item["id"]): str(item["name"])
    for item in ACTION_CONTRACT_PAYLOAD["actions"]
}
LEGACY_ACTION_COUNT = 7


def _action_vector_length(value: Any) -> int | None:
    """Return supported action-vector width (legacy 7 or canonical contract width)."""
    if not isinstance(value, list):
        return None
    if len(value) in {LEGACY_ACTION_COUNT, len(ACTION_NAMES)}:
        return len(value)
    return None


STRATEGY_NAMES = (
    "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
    "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
)


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _int(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    try:
        return int(value)
    except (TypeError, ValueError, OverflowError):
        return None


def _number(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return result if math.isfinite(result) else None


def _first(mapping: Mapping[str, Any], *keys: str) -> Any:
    for key in keys:
        if mapping.get(key) is not None:
            return mapping[key]
    return None


def _valid_numeric_vector(value: Any, expected_length: int | None = None) -> bool:
    if not isinstance(value, list) or not value:
        return False
    if expected_length is not None and len(value) != expected_length:
        return False
    return all(_number(item) is not None for item in value)


def _identity(record: Mapping[str, Any]) -> tuple[int, int | None, int | None, int] | None:
    player = _int(_first(record, "player_id", "player"))
    player_sequence = _int(record.get("player_decision_sequence"))
    if player is None or player_sequence is None or player_sequence < 0:
        return None
    engine_match = _int(_first(record, "engine_match_id", "episode_id"))
    decision_sequence = _int(record.get("decision_sequence"))
    return player, engine_match, decision_sequence, player_sequence


def _event_identity(event: Mapping[str, Any]) -> tuple[int, int | None, int | None, int] | None:
    payload = _mapping(event.get("payload"))
    diagnostics = _mapping(_first(payload, "policy_diagnostics", "diagnostics"))
    merged = dict(event)
    merged.update(payload)
    merged.update(diagnostics)
    return _identity(merged)


def _type_distribution(policy_output: Mapping[str, Any]) -> Mapping[str, Any]:
    distributions = policy_output.get("distributions")
    if isinstance(distributions, list):
        for item in distributions:
            if isinstance(item, Mapping) and str(item.get("head", "")).casefold() == "type":
                return item
    return {}


def _strategy_evidence(policy_output: Mapping[str, Any]) -> dict[str, Any]:
    decision = _mapping(policy_output.get("strategy_decision"))
    trace = _mapping(policy_output.get("neural_trace"))
    heads = trace.get("hierarchical_heads")
    head = next(
        (item for item in heads if isinstance(item, Mapping)
         and str(item.get("name", "")).casefold() == "strategy"),
        {},
    ) if isinstance(heads, list) else {}
    logits = _first(decision, "strategy_logits", "logits") or head.get("logits")
    probabilities = _first(decision, "strategy_probabilities", "probabilities") or head.get("probabilities")
    mask = _first(decision, "strategy_mask", "mask", "masks") or head.get("mask", head.get("masks"))
    selected_logits = logits if isinstance(logits, list) else decision.get("logits")
    selected_probabilities = probabilities if isinstance(probabilities, list) else None
    selected_mask = mask if isinstance(mask, list) else None
    pre_mask_logits = _first(decision, "strategy_pre_mask_logits", "pre_mask_logits")
    head_input = decision.get("strategy_head_input")
    recurrent_features = decision.get("strategy_recurrent_features")
    strategy_context = decision.get("strategy_context")
    previous_strategy_id = _int(decision.get("strategy_previous_id_input"))
    vectors_valid = (
        _valid_numeric_vector(selected_logits, len(STRATEGY_NAMES))
        and _valid_numeric_vector(selected_probabilities, len(STRATEGY_NAMES))
        and isinstance(selected_mask, list)
        and len(selected_mask) == len(STRATEGY_NAMES)
        and all(type(item) is bool for item in selected_mask)
    )
    provenance_valid = (
        decision.get("strategy_head_input_contract") == "tft.ppo.strategy-head-input.v1"
        and _valid_numeric_vector(head_input)
        and _valid_numeric_vector(recurrent_features)
        and len(head_input) == len(recurrent_features) + len(STRATEGY_NAMES)
        and _valid_numeric_vector(strategy_context, 2)
        and previous_strategy_id is not None
        and -1 <= previous_strategy_id < len(STRATEGY_NAMES)
    )
    selected_id = _int(_first(decision, "sampled_strategy_id", "active_strategy_id", "selected"))
    selected_name = _first(decision, "sampled_strategy", "active_strategy")
    if selected_id is None and selected_name is None:
        selection_integrity = "missing_selection"
    elif selected_id is None or selected_name is None:
        selection_integrity = "partial_selection"
    elif not 0 <= selected_id < len(STRATEGY_NAMES):
        selection_integrity = "strategy_id_out_of_range"
    elif selected_name != STRATEGY_NAMES[selected_id]:
        selection_integrity = "catalog_name_id_mismatch"
    elif isinstance(selected_mask, list) and len(selected_mask) == len(STRATEGY_NAMES):
        selection_integrity = (
            "selected_strategy_masked"
            if selected_mask[selected_id] is not True
            else "catalog_valid_mask_valid"
        )
    else:
        selection_integrity = "catalog_valid_mask_not_persisted"
    sampling_status = decision.get("sampling_status")
    catalog_identity_valid = (
        selected_id is not None
        and 0 <= selected_id < len(STRATEGY_NAMES)
        and selected_name == STRATEGY_NAMES[selected_id]
    )
    if not catalog_identity_valid:
        active_strategy_provenance = (
            "invalid" if selected_id is not None or selected_name is not None
            else "unknown"
        )
    elif sampling_status == "sampled_at_boundary":
        active_strategy_provenance = (
            "selected_at_boundary"
            if decision.get("decision_valid") is True
            and isinstance(selected_mask, list)
            and len(selected_mask) == len(STRATEGY_NAMES)
            and selected_mask[selected_id] is True
            else "invalid"
        )
    elif sampling_status == "retained_previous_strategy":
        active_strategy_provenance = "retained_previous"
    else:
        active_strategy_provenance = "unknown"

    strategy_validation = _validate_strategy_distribution(
        selected_logits, selected_mask, selected_probabilities, selected_id,
    )
    return {
        "selected_id": selected_id,
        "selected_name": selected_name,
        "active_strategy_provenance": active_strategy_provenance,
        "selection_integrity": selection_integrity,
        "decision_valid": decision.get("decision_valid"),
        "boundary_reason": decision.get("boundary_reason"),
        "log_probability": _number(decision.get("strategy_log_probability")),
        "entropy": _number(decision.get("strategy_entropy")),
        "logits": selected_logits,
        "probabilities": selected_probabilities,
        "mask": selected_mask,
        "pre_mask_logits": pre_mask_logits,
        "head_input_contract": decision.get("strategy_head_input_contract"),
        "head_input": head_input,
        "recurrent_features": recurrent_features,
        "previous_strategy_id_input": previous_strategy_id,
        "sampling_status": decision.get("sampling_status"),
        "strategy_context": strategy_context,
        "evidence_status": (
            "complete" if vectors_valid
            else "partial" if any(isinstance(value, list) for value in (selected_logits, selected_probabilities, selected_mask))
            else "not_persisted"
        ),
        "provenance_status": (
            "complete" if provenance_valid
            else "invalid" if any(value is not None for value in (head_input, recurrent_features, strategy_context, previous_strategy_id))
            else "context_missing" if vectors_valid
            else "not_persisted"
        ),
        "distribution_validation": strategy_validation,
    }



def _validate_strategy_distribution(
    logits: Any, mask: Any, probabilities: Any, selected_id: Any,
    *, tolerance: float = 1e-6,
) -> dict[str, Any]:
    """Validate the strategy head independently from the action head."""
    valid_mask = (
        isinstance(mask, list)
        and len(mask) == len(STRATEGY_NAMES)
        and all(type(value) is bool for value in mask)
        and any(mask)
    )
    valid_logits = _valid_numeric_vector(logits, len(STRATEGY_NAMES))
    valid_probabilities = _valid_numeric_vector(probabilities, len(STRATEGY_NAMES))
    errors: list[str] = []
    if not valid_mask:
        errors.append("strategy_mask_missing_or_invalid")
    if not valid_logits:
        errors.append("strategy_logits_missing_or_invalid")
    if not valid_probabilities:
        errors.append("strategy_probabilities_missing_or_invalid")
    maximum_error = None
    entropy = None
    if valid_mask and valid_logits and valid_probabilities:
        legal = [index for index, allowed in enumerate(mask) if allowed]
        maximum = max(float(logits[index]) for index in legal)
        weights = [
            math.exp(float(logits[index]) - maximum) if mask[index] else 0.0
            for index in range(len(STRATEGY_NAMES))
        ]
        total = sum(weights)
        expected = [weight / total for weight in weights] if total > 0 else []
        maximum_error = max(
            abs(float(probabilities[index]) - expected[index])
            for index in range(len(STRATEGY_NAMES))
        ) if expected else None
        if maximum_error is None or maximum_error > tolerance:
            errors.append("strategy_probability_softmax_mismatch")
        if any(
            abs(float(probabilities[index])) > tolerance
            for index, allowed in enumerate(mask) if not allowed
        ):
            errors.append("strategy_masked_probability_nonzero")
        if abs(sum(float(value) for value in probabilities) - 1.0) > tolerance:
            errors.append("strategy_probability_sum_not_one")
        entropy = -sum(
            float(value) * math.log(float(value))
            for value in probabilities if float(value) > 0.0
        )
    selected = _int(selected_id)
    if selected is None or not 0 <= selected < len(STRATEGY_NAMES):
        errors.append("strategy_selected_missing_or_invalid")
    elif valid_mask and not mask[selected]:
        errors.append("strategy_selected_action_masked")
    return {
        "status": "invalid" if errors else "valid",
        "errors": errors,
        "softmax_max_abs_error": maximum_error,
        "entropy_nats": entropy,
    }

def _strategy_head_missing_fields(strategy: Mapping[str, Any]) -> list[str]:
    """Name the exact persisted strategy-head provenance fields that are absent/invalid."""
    missing = []
    if strategy.get("head_input_contract") != "tft.ppo.strategy-head-input.v1":
        missing.append("strategy_head_input_contract")
    if not _valid_numeric_vector(strategy.get("head_input")):
        missing.append("strategy_head_input")
    recurrent = strategy.get("recurrent_features")
    if not _valid_numeric_vector(recurrent):
        missing.append("strategy_recurrent_features")
    head_input = strategy.get("head_input")
    if _valid_numeric_vector(head_input) and _valid_numeric_vector(recurrent):
        if len(head_input) != len(recurrent) + len(STRATEGY_NAMES):
            missing.append("strategy_head_input_shape")
    if not _valid_numeric_vector(strategy.get("strategy_context"), 2):
        missing.append("strategy_context")
    previous = strategy.get("previous_strategy_id_input")
    if previous is None or not -1 <= previous < len(STRATEGY_NAMES):
        missing.append("strategy_previous_id_input")
    return missing


def _softmax_from_masked_logits(logits: Any, mask: Any) -> list[float] | None:
    """Rebuild probabilities offline from persisted post-mask logits and matching mask."""
    vector_length = _action_vector_length(logits)
    if vector_length is None or not _valid_numeric_vector(logits, vector_length):
        return None
    if (
        not isinstance(mask, list)
        or len(mask) != vector_length
        or any(type(value) is not bool for value in mask)
        or not any(mask)
    ):
        return None
    values = [_number(value) for value in logits]
    legal = [index for index, allowed in enumerate(mask) if allowed]
    maximum = max(values[index] for index in legal)
    weights = [
        math.exp(values[index] - maximum) if mask[index] else 0.0
        for index in range(vector_length)
    ]
    denominator = sum(weights)
    if not math.isfinite(denominator) or denominator <= 0.0:
        return None
    return [weight / denominator for weight in weights]


def _validate_action_distribution(
    logits: Any,
    mask: Any,
    probabilities: Any,
    selected_id: Any,
    selected_probability: Any,
    deterministic: Any,
    *,
    tolerance: float = 1e-6,
) -> dict[str, Any]:
    """Validate persisted PPO action evidence for its captured vector width."""
    errors: list[str] = []
    vector_length = _action_vector_length(mask)
    legal_mask = (
        vector_length is not None
        and all(type(value) is bool for value in mask)
        and any(mask)
    )
    valid_logits = (
        vector_length is not None
        and _valid_numeric_vector(logits, vector_length)
    )
    derived = (
        _softmax_from_masked_logits(logits, mask)
        if legal_mask and valid_logits else None
    )
    persisted_valid = (
        vector_length is not None
        and _valid_numeric_vector(probabilities, vector_length)
    )
    source = "persisted" if persisted_valid else "unavailable"
    effective = list(probabilities) if persisted_valid else derived
    if not legal_mask:
        errors.append("action_mask_missing_or_invalid")
    if derived is None:
        errors.append("masked_logits_missing_or_invalid")
    if effective is None:
        errors.append("probabilities_unavailable")
    if effective is not None and legal_mask:
        if any(
            abs(float(effective[i])) > tolerance
            for i, allowed in enumerate(mask) if not allowed
        ):
            errors.append("masked_action_probability_nonzero")
        if any(float(value) < -tolerance for value in effective):
            errors.append("negative_probability")
        if abs(sum(float(value) for value in effective) - 1.0) > tolerance:
            errors.append("probability_sum_not_one")
    if persisted_valid and derived is not None:
        if any(
            abs(float(probabilities[i]) - derived[i]) > tolerance
            for i in range(vector_length)
        ):
            errors.append("persisted_probability_softmax_mismatch")
    elif not persisted_valid and derived is not None:
        source = "reconstructed_from_masked_logits"

    selected = _int(selected_id)
    selected_p = _number(selected_probability)
    selection_limit = vector_length if vector_length is not None else len(ACTION_NAMES)
    if selected is None or not 0 <= selected < selection_limit:
        errors.append("selected_action_missing_or_out_of_range")
    elif legal_mask and not mask[selected]:
        errors.append("selected_action_masked")
    elif effective is not None:
        expected = float(effective[selected])
        if selected_p is not None and abs(selected_p - expected) > tolerance:
            errors.append("selected_probability_mismatch")
        if selected_p is None:
            selected_p = expected
        if deterministic is True and legal_mask:
            best = max(
                (index for index, allowed in enumerate(mask) if allowed),
                key=lambda index: float(logits[index]),
            )
            if selected != best:
                errors.append("deterministic_selection_not_masked_argmax")

    entropy = None
    if effective is not None:
        entropy = -sum(
            float(p) * math.log(float(p)) for p in effective if float(p) > 0.0
        )
    return {
        "status": (
            "incomplete" if not legal_mask or derived is None or effective is None
            else "invalid" if errors
            else "valid" if persisted_valid
            else "probabilities_reconstructed"
        ),
        "errors": errors,
        "probability_source": source,
        "softmax_max_abs_error": (
            max(
                abs(float(probabilities[i]) - derived[i])
                for i in range(vector_length)
            )
            if persisted_valid and derived is not None else None
        ),
        "probability_sum": (
            sum(float(value) for value in effective)
            if effective is not None else None
        ),
        "entropy_nats": entropy,
        "selected_probability": selected_p,
        "probabilities": effective,
    }


def _action_evidence(
    policy_output: Mapping[str, Any],
    policy_input: Mapping[str, Any],
    deterministic: Any = None,
) -> dict[str, Any]:
    distribution = _type_distribution(policy_output)
    action = policy_output.get("action")
    action_type = _int(action[0]) if isinstance(action, list) and action else None
    mask = distribution.get("mask")
    if not isinstance(mask, list):
        masks = policy_input.get("action_masks")
        if isinstance(masks, Mapping):
            mask = masks.get("type")
        elif isinstance(masks, list) and masks and isinstance(masks[0], list):
            mask = masks[0]
    logits = distribution.get("logits")
    persisted_probabilities = distribution.get("probabilities")
    validation = _validate_action_distribution(
        logits, mask, persisted_probabilities, action_type,
        distribution.get("selected_probability"), deterministic,
    )
    probabilities = validation["probabilities"]
    return {
        "selected_id": action_type,
        "selected_name": _first(policy_output, "action_name") or ACTION_NAMES.get(action_type, "UNKNOWN"),
        "logits": logits if isinstance(logits, list) else None,
        "pre_mask_logits": distribution.get("pre_mask_logits"),
        "probabilities": probabilities,
        "persisted_probabilities": (
            persisted_probabilities
            if (
                _action_vector_length(mask) is not None
                and _valid_numeric_vector(
                    persisted_probabilities, _action_vector_length(mask)
                )
            )
            else None
        ),
        "mask": mask if isinstance(mask, list) else None,
        "selected_probability": validation["selected_probability"],
        "entropy": validation["entropy_nats"],
        "probability_validation": validation,
        "evidence_status": (
            "complete"
            if (
                _action_vector_length(mask) is not None
                and _valid_numeric_vector(logits, _action_vector_length(mask))
                and all(type(value) is bool for value in mask)
                and any(mask)
            )
            else "partial" if isinstance(logits, list) or isinstance(mask, list)
            else "not_persisted"
        ),
    }

def _event_index(events: Iterable[dict[str, Any]]) -> dict[tuple[int, int | None, int | None, int], list[dict[str, Any]]]:
    index: dict[tuple[int, int | None, int | None, int], list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        if str(event.get("event_type", "")).casefold() not in {"action", "player_action", "decision"}:
            continue
        key = _event_identity(event)
        if key is not None:
            index[key].append(event)
    return index


def _event_action(
    event: Mapping[str, Any],
) -> tuple[str | None, list[Any] | None, str | None]:
    payload = _mapping(event.get("payload"))
    action = _first(payload, "action", "action_executed") or _first(event, "action", "action_executed")
    name = _first(payload, "action_name", "executed_action_name") or _first(event, "action_name")
    if name is None and isinstance(action, list) and action:
        name = ACTION_NAMES.get(_int(action[0]), "UNKNOWN")
    legal_audit = _mapping(payload.get("legal_action_audit"))
    source = _first(legal_audit, "action_source") or _first(
        payload, "action_source", "execution_source",
    )
    normalized_source = (
        source if isinstance(source, str) and source in {"policy", "forced_or_fallback"}
        else None
    )
    return (
        str(name) if name is not None else None,
        action if isinstance(action, list) else None,
        normalized_source,
    )


def build_rows(reader: ViewerSQLiteAuditReader) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    events = list(reader.iter_player_events(player_id) for player_id in reader.player_ids())
    flattened_events = [event for player_events in events for event in player_events]
    event_index = _event_index(flattened_events)
    rows: list[dict[str, Any]] = []
    counters: Counter[str] = Counter()

    for record in reader.iter_decision_context():
        if record.get("record_type") not in (None, "policy_decision_context"):
            continue
        identity = _identity(record)
        if identity is None:
            counters["context_missing_identity"] += 1
            continue
        player_id, engine_match_id, decision_sequence, player_sequence = identity
        policy_input = _mapping(record.get("policy_input"))
        policy_output = _mapping(record.get("policy_output"))
        action = _action_evidence(policy_output, policy_input, record.get("deterministic"))
        strategy = _strategy_evidence(policy_output)
        native = _mapping(record.get("native_player_state"))
        economy = _mapping(native.get("economy"))
        context = _mapping(policy_output.get("decision_context"))
        gold = _number(
            _first(context, "gold") if context and context.get("gold") is not None
            else _first(economy, "gold") if economy.get("gold") is not None
            else native.get("gold")
        )
        hp = _number(_first(context, "hp", "health") if context else _first(native, "hp", "health"))
        level = _number(_first(context, "level") if context else native.get("level"))
        xp = _number(_first(context, "xp") if context else native.get("xp"))
        stage = _first(record, "stage", "round")
        deterministic = record.get("deterministic")
        matches = event_index.get(identity, [])
        if not matches:
            # Older event payloads may not carry engine_match_id. Fall back only
            # when the player/sequence pair is unique; never silently guess.
            fallback = [
                items for key, items in event_index.items()
                if key[0] == player_id and key[3] == player_sequence
            ]
            matches = fallback[0] if len(fallback) == 1 else []
        executed_name, executed_action, execution_source = (
            _event_action(matches[0]) if len(matches) == 1 else (None, None, None)
        )
        if len(matches) == 1:
            counters["event_matched"] += 1
        elif not matches:
            counters["event_unmatched"] += 1
        else:
            counters["event_ambiguous"] += 1

        row = {
            "player_id": player_id,
            "engine_match_id": engine_match_id,
            "decision_sequence": decision_sequence,
            "player_decision_sequence": player_sequence,
            "stage": stage,
            "deterministic": deterministic,
            "gold": gold,
            "hp": hp,
            "level": level,
            "xp": xp,
            "action": action,
            "strategy": strategy,
            "executed_action_name": executed_name,
            "executed_action": executed_action,
            "execution_source": execution_source,
            "action_name_matches_policy": (
                executed_name == action["selected_name"]
                if executed_name is not None and action.get("selected_name") is not None
                else None
            ),
            "execution_matches_policy": (
                execution_source == "policy"
                and executed_name == action["selected_name"]
                if execution_source is not None and executed_name is not None
                and action.get("selected_name") is not None
                else None
            ),
            "event_match_count": len(matches),
            "policy_output_status": policy_output.get("status"),
            "checkpoint_sha256": record.get("checkpoint_sha256"),
        }
        rows.append(row)
        counters["contexts"] += 1
        counters[f"action_evidence_{action['evidence_status']}"] += 1
        counters[f"strategy_evidence_{strategy['evidence_status']}"] += 1
        counters[f"strategy_selection_{strategy['selection_integrity']}"] += 1

    rows.sort(key=lambda row: (
        row["player_id"], row["player_decision_sequence"],
        row["engine_match_id"] if row["engine_match_id"] is not None else -1,
    ))
    summary = {
        "match_id": reader.match_id,
        "schema_version": reader.session_metadata.get("schema_version"),
        "sqlite_integrity": reader.integrity,
        "sqlite_counts": reader.counts(),
        "reconciliation": dict(sorted(counters.items())),
    }
    return rows, summary


def _strategy_action_probability_summary(
    rows: Iterable[Mapping[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Aggregate the PPO action-type distribution under each active strategy."""
    accumulators: dict[tuple[str, str], dict[str, float]] = defaultdict(
        lambda: {
            "legal_decisions": 0,
            "probability_sum": 0.0,
            "selected_count": 0,
            "selected_probability_sum": 0.0,
        }
    )
    strategy_counts: Counter[str] = Counter()
    boundary_counts: Counter[str] = Counter()
    retained_counts: Counter[str] = Counter()
    missing_distribution = 0
    complete_distribution = 0

    unknown_active_strategy = 0
    invalid_active_strategy = 0
    for row in rows:
        strategy = _mapping(row.get("strategy"))
        strategy_name = strategy.get("selected_name")
        provenance = strategy.get("active_strategy_provenance", "unknown")
        if provenance == "unknown":
            unknown_active_strategy += 1
            continue
        if provenance == "invalid":
            invalid_active_strategy += 1
            continue
        if not isinstance(strategy_name, str) or strategy_name not in STRATEGY_NAMES:
            invalid_active_strategy += 1
            continue
        strategy_counts[strategy_name] += 1
        if provenance == "selected_at_boundary":
            boundary_counts[strategy_name] += 1
        elif provenance == "retained_previous":
            retained_counts[strategy_name] += 1

        action = _mapping(row.get("action"))
        probabilities = action.get("probabilities")
        mask = action.get("mask")
        vector_length = _action_vector_length(mask)
        if (
            vector_length is None
            or not _valid_numeric_vector(probabilities, vector_length)
            or any(type(value) is not bool for value in mask)
        ):
            missing_distribution += 1
            continue
        complete_distribution += 1
        selected_id = _int(action.get("selected_id"))
        selected_probability = _number(action.get("selected_probability"))
        if (
            selected_probability is None
            and selected_id is not None
            and 0 <= selected_id < len(probabilities)
        ):
            selected_probability = _number(probabilities[selected_id])

        for action_id, action_name in ACTION_NAMES.items():
            if action_id >= len(mask) or not mask[action_id]:
                continue
            bucket = accumulators[(strategy_name, action_name)]
            bucket["legal_decisions"] += 1
            bucket["probability_sum"] += float(probabilities[action_id])
            if selected_id == action_id and selected_probability is not None:
                bucket["selected_count"] += 1
                bucket["selected_probability_sum"] += selected_probability

    summary_rows = []
    for (strategy_name, action_name), values in sorted(accumulators.items()):
        legal_count = int(values["legal_decisions"])
        selected_count = int(values["selected_count"])
        summary_rows.append({
            "strategy": strategy_name,
            "action": action_name,
            "legal_decisions": legal_count,
            "mean_probability_when_legal": (
                values["probability_sum"] / legal_count if legal_count else None
            ),
            "selected_count": selected_count,
            "mean_probability_when_selected": (
                values["selected_probability_sum"] / selected_count
                if selected_count else None
            ),
        })
    coverage = {
        "strategy_contexts": sum(strategy_counts.values()),
        "active_strategy_unknown": unknown_active_strategy,
        "active_strategy_invalid": invalid_active_strategy,
        "action_distributions_complete": complete_distribution,
        "action_distributions_missing": missing_distribution,
        "strategy_boundary_counts": dict(sorted(boundary_counts.items())),
        "strategy_retained_counts": dict(sorted(retained_counts.items())),
    }
    return summary_rows, coverage


def _strategy_choice_margin_summary(
    rows: Iterable[Mapping[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Summarize the selected strategy's margin over its best legal alternative."""
    grouped: dict[str, dict[str, float]] = defaultdict(
        lambda: {
            "decisions": 0,
            "selected_probability_sum": 0.0,
            "alternative_probability_sum": 0.0,
            "probability_margin_sum": 0.0,
            "logit_margin_sum": 0.0,
        }
    )
    coverage = Counter()
    for row in rows:
        strategy = _mapping(row.get("strategy"))
        if strategy.get("sampling_status") != "sampled_at_boundary" or strategy.get("decision_valid") is False:
            continue
        coverage["strategy_boundaries"] += 1
        probabilities = strategy.get("probabilities")
        mask = strategy.get("mask")
        logits = strategy.get("pre_mask_logits")
        if not _valid_numeric_vector(probabilities, len(STRATEGY_NAMES)) or (
            not isinstance(mask, list)
            or len(mask) != len(STRATEGY_NAMES)
            or any(type(value) is not bool for value in mask)
        ):
            coverage["boundary_evidence_missing"] += 1
            continue
        if not _valid_numeric_vector(logits, len(STRATEGY_NAMES)):
            logits = strategy.get("logits")
        if not _valid_numeric_vector(logits, len(STRATEGY_NAMES)):
            coverage["boundary_logits_missing"] += 1
            continue
        selected_id = _int(strategy.get("selected_id"))
        strategy_name = strategy.get("selected_name")
        if (
            selected_id is None or not 0 <= selected_id < len(STRATEGY_NAMES)
            or not isinstance(strategy_name, str) or not strategy_name
            or not mask[selected_id]
        ):
            coverage["boundary_selection_invalid"] += 1
            continue
        alternatives = [
            index for index, legal in enumerate(mask)
            if legal and index != selected_id
        ]
        if not alternatives:
            coverage["boundary_without_legal_alternative"] += 1
            continue
        best_alternative = max(alternatives, key=lambda index: float(probabilities[index]))
        selected_probability = float(probabilities[selected_id])
        alternative_probability = float(probabilities[best_alternative])
        logit_margin = float(logits[selected_id]) - float(logits[best_alternative])
        bucket = grouped[strategy_name]
        bucket["decisions"] += 1
        bucket["selected_probability_sum"] += selected_probability
        bucket["alternative_probability_sum"] += alternative_probability
        bucket["probability_margin_sum"] += selected_probability - alternative_probability
        bucket["logit_margin_sum"] += logit_margin
        coverage["boundary_evidence_complete"] += 1

    result = []
    for strategy_name, values in sorted(grouped.items()):
        count = int(values["decisions"])
        result.append({
            "selected_strategy": strategy_name,
            "decisions": count,
            "mean_selected_probability": values["selected_probability_sum"] / count,
            "mean_best_alternative_probability": values["alternative_probability_sum"] / count,
            "mean_probability_margin": values["probability_margin_sum"] / count,
            "mean_logit_margin": values["logit_margin_sum"] / count,
        })
    return result, dict(sorted(coverage.items()))


def _filter_reason(row: Mapping[str, Any], gold_min: float, critical_hp: float) -> str:
    """Classify export eligibility without treating absent evidence as a negative."""
    action = _mapping(row.get("action"))
    mask = action.get("mask")
    mask_valid = (
        _action_vector_length(mask) is not None
        and all(type(value) is bool for value in mask)
        and any(mask)
    )
    economic_legal = bool(mask_valid and any(mask[index] for index in (1, 2)))
    gold = _number(row.get("gold"))
    hp = _number(row.get("hp"))
    if gold is not None and gold >= gold_min:
        return "included_high_gold"
    if economic_legal:
        return "included_buy_xp_or_reroll_legal"
    if not mask_valid:
        return "excluded_action_mask_missing_or_invalid"
    if hp is not None and hp <= critical_hp:
        return "excluded_critical_hp_without_legal_economic_action"
    if gold is None:
        return "excluded_missing_gold_without_legal_economic_action"
    return "excluded_below_gold_threshold_without_legal_economic_action"


def _filtered(row: Mapping[str, Any], gold_min: float, critical_hp: float) -> bool:
    return _filter_reason(row, gold_min, critical_hp).startswith("included_")


def export(session: Path, out_dir: Path, *, gold_min: float, critical_hp: float,
           expected_match_id: str | None = None) -> dict[str, Any]:
    database = session if session.is_file() else session / "viewer_session.sqlite3"
    out_dir.mkdir(parents=True, exist_ok=True)
    with ViewerSQLiteAuditReader(database, expected_match_id=expected_match_id) as reader:
        rows, summary = build_rows(reader)

    filter_reconciliation = Counter(
        _filter_reason(row, gold_min, critical_hp) for row in rows
    )
    selected = [row for row in rows if _filtered(row, gold_min, critical_hp)]
    excluded_contexts = [
        (row, _filter_reason(row, gold_min, critical_hp))
        for row in rows
        if not _filtered(row, gold_min, critical_hp)
    ]
    jsonl_path = out_dir / "ppo_decision_logits.jsonl"
    csv_path = out_dir / "ppo_decision_logits.csv"
    report_path = out_dir / "ppo_decision_logits.md"

    with jsonl_path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in selected:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n")

    columns = (
        "player_id", "player_decision_sequence", "engine_match_id", "decision_sequence",
        "stage", "deterministic", "gold", "hp", "level", "xp",
        "action_name", "action_selected_id", "buy_xp_legal", "buy_xp_logit",
        "buy_xp_probability", "reroll_legal", "reroll_logit", "reroll_probability",
        "strategy_name", "strategy_selected_id", "strategy_evidence_status",
        "executed_action_name", "execution_source", "action_name_matches_policy",
        "execution_matches_policy", "event_match_count",
    )
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for row in selected:
            action = _mapping(row["action"])
            mask = action.get("mask") if isinstance(action.get("mask"), list) else []
            logits = action.get("logits") if isinstance(action.get("logits"), list) else []
            probabilities = action.get("probabilities") if isinstance(action.get("probabilities"), list) else []
            strategy = _mapping(row["strategy"])
            writer.writerow({
                "player_id": row["player_id"],
                "player_decision_sequence": row["player_decision_sequence"],
                "engine_match_id": row["engine_match_id"],
                "decision_sequence": row["decision_sequence"],
                "stage": row["stage"],
                "deterministic": row["deterministic"],
                "gold": row["gold"], "hp": row["hp"], "level": row["level"], "xp": row["xp"],
                "action_name": action.get("selected_name"),
                "action_selected_id": action.get("selected_id"),
                "buy_xp_legal": mask[2] if len(mask) > 2 else "",
                "buy_xp_logit": logits[2] if len(logits) > 2 else "",
                "buy_xp_probability": probabilities[2] if len(probabilities) > 2 else "",
                "reroll_legal": mask[1] if len(mask) > 1 else "",
                "reroll_logit": logits[1] if len(logits) > 1 else "",
                "reroll_probability": probabilities[1] if len(probabilities) > 1 else "",
                "strategy_name": strategy.get("selected_name"),
                "strategy_selected_id": strategy.get("selected_id"),
                "strategy_evidence_status": strategy.get("evidence_status"),
                "executed_action_name": row["executed_action_name"],
                "execution_source": row["execution_source"] or "",
                "action_name_matches_policy": row["action_name_matches_policy"],
                "execution_matches_policy": row["execution_matches_policy"],
                "event_match_count": row["event_match_count"],
            })

    action_counts = Counter(str(_mapping(row["action"]).get("selected_name")) for row in rows)
    strategy_counts = Counter(
        str(_mapping(row["strategy"]).get("selected_name"))
        for row in rows
        if _mapping(row["strategy"]).get("active_strategy_provenance")
        in {"selected_at_boundary", "retained_previous"}
    )
    strategy_action_counts = Counter(
        (
            str(_mapping(row["strategy"]).get("selected_name")),
            str(_mapping(row["action"]).get("selected_name") or "UNKNOWN"),
        )
        for row in rows
        if _mapping(row.get("strategy")).get("active_strategy_provenance") == "selected_at_boundary"
    )
    strategy_provenance_counts = Counter(
        str(_mapping(row["strategy"]).get("provenance_status") or "unknown")
        for row in rows
    )
    strategy_action_probability_rows, strategy_action_probability_coverage = (
        _strategy_action_probability_summary(rows)
    )
    strategy_choice_margin_rows, strategy_choice_margin_coverage = (
        _strategy_choice_margin_summary(rows)
    )
    action_validation_counts = Counter(
        str(_mapping(row.get("action")).get("probability_validation", {}).get("status", "incomplete"))
        for row in rows
    )
    action_validation_errors = Counter(
        error
        for row in rows
        for error in _mapping(_mapping(row.get("action")).get("probability_validation")).get("errors", [])
    )
    strategy_distribution_counts = Counter(
        str(_mapping(_mapping(row.get("strategy")).get("distribution_validation")).get("status", "incomplete"))
        for row in rows
    )
    strategy_distribution_errors = Counter(
        error
        for row in rows
        for error in _mapping(_mapping(row.get("strategy")).get("distribution_validation")).get("errors", [])
    )
    action_probability_sources = Counter(
        str(_mapping(row.get("action")).get("probability_validation", {}).get("probability_source", "unavailable"))
        for row in rows
    )
    matched = summary["reconciliation"].get("event_matched", 0)
    execution_source_counts = Counter(
        str(row.get("execution_source") or "unknown") for row in rows
    )
    execution_policy_counts = Counter(
        str(row.get("execution_matches_policy"))
        if row.get("execution_matches_policy") is not None else "unknown"
        for row in rows
    )
    report = [
        "# Offline PPO logits and masks — export and structural validation",
        "> Relatório mecânico de cobertura, schema e integridade matemática. Não avalia qualidade das decisões, oportunidade econômica, adequação estratégica nem resultado de gameplay; essas conclusões exigem auditoria manual dos logits brutos e dos logs dos jogadores.", "",
        f"- Match: `{summary['match_id']}`",
        f"- SQLite schema: {summary['schema_version']} · integrity: {summary['sqlite_integrity']}",
        f"- Canonical SQLite decision contexts: {summary['sqlite_counts'].get('decision_context', len(rows))} · contexts with valid identity: {len(rows)} · exported: {len(selected)} · excluded by explicit filter: {len(rows) - len(selected)}.",
        f"- Contexts without usable identity: {summary['reconciliation'].get('context_missing_identity', 0)}.",
        f"- Action contract catalog: {len(ACTION_NAMES)} actions from {ACTION_CONTRACT_PAYLOAD['contract_id']} v{ACTION_CONTRACT_PAYLOAD['version']}; legacy 7-action records are accepted only when their logits and masks both have that width.",
        f"- Filter: gold >= {gold_min:g}, critical HP <= {critical_hp:g}, or BUY_XP/REROLL legal.",
        f"- Action-event reconciliation: matched={matched}, unmatched={summary['reconciliation'].get('event_unmatched', 0)}, ambiguous={summary['reconciliation'].get('event_ambiguous', 0)}.",
        f"- Execution source (matched events only when persisted): {dict(sorted(execution_source_counts.items()))}.",
        f"- Execution matches PPO policy (requires source=policy and equal action name): {dict(sorted(execution_policy_counts.items()))}.",
        "- Same-name forced/fallback actions are not counted as PPO policy executions; missing source remains unknown.",
        "", "## Evidence coverage", "",
        f"- Action logits/masks: complete={summary['reconciliation'].get('action_evidence_complete', 0)}, partial={summary['reconciliation'].get('action_evidence_partial', 0)}, missing={summary['reconciliation'].get('action_evidence_not_persisted', 0)}.",
        f"- Strategy logits/masks: complete={summary['reconciliation'].get('strategy_evidence_complete', 0)}, partial={summary['reconciliation'].get('strategy_evidence_partial', 0)}, missing={summary['reconciliation'].get('strategy_evidence_not_persisted', 0)}.",
        f"- Exact strategy-head input provenance: {dict(sorted(strategy_provenance_counts.items()))}.",
        "", "## Action distribution mathematical validation", "",
        f"- Validation status (all identity-valid contexts): {dict(sorted(action_validation_counts.items()))}.",
        f"- Probability source: {dict(sorted(action_probability_sources.items()))}.",
        f"- Validation errors: {dict(sorted(action_validation_errors.items())) or 'none'}.",
        f"- Strategy-head validation (independent): {dict(sorted(strategy_distribution_counts.items()))}.",
        f"- Strategy-head validation errors: {dict(sorted(strategy_distribution_errors.items())) or 'none'}.",
        "- Probabilities absent from the persisted record are reconstructed offline from the persisted post-mask logits and legal-action mask; the policy is never rerun.",
        "- Entropy is calculated from the effective probability vector. Deterministic records are checked against masked argmax; stochastic records are checked for legal selection and selected-probability consistency only.",
        "- Strategy-head probabilities are validated separately and are never substituted for action-head probabilities.",
        "", "## Policy selections — all identity-valid SQLite contexts (not only the filtered JSONL)", "",
        "| Action | Decisions |", "|---|---:|",
    ]
    report.extend(f"| {name} | {count} |" for name, count in sorted(action_counts.items()))
    report.extend(["", "| Strategy | Decisions |", "|---|---:|"])
    report.extend(f"| {name} | {count} |" for name, count in sorted(strategy_counts.items()))
    report.extend([
        "", "## Strategy boundary → PPO action distribution", "",
        "| Strategy sampled at boundary | PPO action selected | Decisions |",
        "|---|---|---:|",
    ])
    report.extend(
        f"| {strategy_name} | {action_name} | {count} |"
        for (strategy_name, action_name), count in sorted(strategy_action_counts.items())
    )
    incomplete_strategy_rows = [
        row for row in rows
        if _mapping(row.get("strategy")).get("provenance_status") != "complete"
    ]
    report.extend([
        "", "## Strategy-head provenance gaps by decision", "",
        f"- Incomplete/invalid provenance records: {len(incomplete_strategy_rows)}.",
        "| Player | Engine match | Decision sequence | Player decision sequence | Active strategy provenance | Head provenance | Missing/invalid fields |",
        "|---:|---:|---:|---:|---|---|---|",
    ])
    for row in incomplete_strategy_rows:
        strategy = _mapping(row.get("strategy"))
        missing_fields = _strategy_head_missing_fields(strategy)
        report.append(
            f"| {row.get('player_id', '—')} | {row.get('engine_match_id', '—')} | "
            f"{row.get('decision_sequence', '—')} | {row.get('player_decision_sequence', '—')} | "
            f"{strategy.get('active_strategy_provenance', 'unknown')} | "
            f"{strategy.get('provenance_status', 'unknown')} | {', '.join(missing_fields) or 'not identified'} |"
        )
    if not incomplete_strategy_rows:
        report.append("| — | — | — | — | — | complete | none |")
    report.extend([
        "", "## Strategy selection → best legal alternative", "",
        f"- Coverage: {strategy_choice_margin_coverage}.",
        "- Margins compare the selected strategy's captured probability/logit with the strongest other legal strategy at the same fresh boundary; this measures the policy's preference, not causal feature attribution.",
        "",
        "| Selected strategy | Decisions | Mean P(selected) | Mean P(best alternative) | Mean probability margin | Mean logit margin |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for item in strategy_choice_margin_rows:
        report.append(
            f"| {item['selected_strategy']} | {item['decisions']} | "
            f"{item['mean_selected_probability']:.6f} | "
            f"{item['mean_best_alternative_probability']:.6f} | "
            f"{item['mean_probability_margin']:.6f} | "
            f"{item['mean_logit_margin']:.6f} |"
        )
    report.extend([
        "", "## Active strategy → PPO action probabilities", "",
        f"- Coverage: {strategy_action_probability_coverage}.",
        "- Unknown/invalid strategy identities are excluded from strategy-conditioned means and counted separately; no strategy is inferred from neighboring decisions.",
        "- Rows are grouped by the strategy recorded as active in each decision context, including retained strategies; means are conditional on that action being legal under the captured mask.",
        "",
        "| Active strategy | PPO action | Legal decisions | Mean P(action) when legal | Selected | Mean P(action) when selected |",
        "|---|---|---:|---:|---:|---:|",
    ])
    for item in strategy_action_probability_rows:
        mean_legal = (
            f"{item['mean_probability_when_legal']:.6f}"
            if item["mean_probability_when_legal"] is not None else "n/a"
        )
        mean_selected = (
            f"{item['mean_probability_when_selected']:.6f}"
            if item["mean_probability_when_selected"] is not None else "n/a"
        )
        report.append(
            f"| {item['strategy']} | {item['action']} | {item['legal_decisions']} | "
            f"{mean_legal} | {item['selected_count']} | {mean_selected} |"
        )
    report.extend([
        "", "## Interpretation guardrails", "",
        "- Logits and masks are the persisted decision-time values. Probabilities are validated from the persisted vector when present; when absent, they are reconstructed offline from the post-mask logits and matching legal-action mask. The policy is never rerun.",
        "- With deterministic inference, the selected action is the masked argmax; a legal action with low probability is not the same as an illegal action.",
        "- Event reconciliation is exact only when identity is unique. Ambiguous or missing matches are retained as such, never guessed.",
        "- Missing historical strategy logits/masks or exact head inputs are reported as unavailable; this exporter does not recompute the policy or invent values.",
        "- The boundary cross-tab counts actions on the same decision as a fresh strategy sample; the probability table above instead groups all rows by the active strategy, including retained strategies.",
        "- Mean action probabilities are computed only across decisions where the action was legal; selected-action probability is averaged only where that action was selected.",
        "- The persisted strategy-head input is the exact concatenated feature vector consumed by strategy_head; recurrent/previous-strategy/context components are retained separately when captured.",
        "- This export is offline and read-only. It does not alter rewards, masks, policy weights, or Evaluator/Controller inputs.",
    ])
    report.extend(["", "## Contextos individuais excluídos do JSONL", ""])
    report.extend([
        "| Player | Engine match | Decision sequence | Player decision sequence | Classification |",
        "|---:|---:|---:|---:|---|",
    ])
    for row, reason in excluded_contexts:
        report.append(
            f"| {row.get('player_id', '—')} | {row.get('engine_match_id', '—')} | "
            f"{row.get('decision_sequence', '—')} | {row.get('player_decision_sequence', '—')} | {reason} |"
        )
    if not excluded_contexts:
        report.append("| — | — | — | — | none |")
    report.extend([
        "- Contextos sem identidade utilizável não podem ser listados por identidade; sua contagem aparece na reconciliação de identidade.",
        "- Staleness não é inferida: sem marcador temporal/proveniência explícito, o status permanece não verificável.",
        "", "## SQLite record counts", "",
    ])
    report.extend(f"- {name}: {count}" for name, count in sorted(summary["sqlite_counts"].items()))
    report.extend(["", "## Export filter reconciliation", ""])
    report.extend(f"- {name}: {count}" for name, count in sorted(filter_reconciliation.items()))
    report.extend([
        "",
        "## Reconciliation counters",
        "",
    ])
    report.extend(f"- {name}: {count}" for name, count in sorted(summary["reconciliation"].items()))
    report.extend(["", "## Files", "", f"- `{jsonl_path.name}`: filtered decision records with full vectors.",
                   f"- `{csv_path.name}`: compact economic/action comparison.",
                   f"- `{report_path.name}`: coverage and reconciliation summary.", ""])
    report_path.write_text("\n".join(report), encoding="utf-8")
    return {
        "match_id": summary["match_id"], "decisions": len(rows),
        "filtered": len(selected), "excluded": len(rows) - len(selected),
        "filter_reconciliation": dict(sorted(filter_reconciliation.items())),
        "jsonl": str(jsonl_path), "csv": str(csv_path), "report": str(report_path),
        "reconciliation": summary["reconciliation"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path, help="Session directory or viewer_session.sqlite3 path")
    parser.add_argument("--out-dir", type=Path, default=None)
    parser.add_argument("--expected-match-id", default=None)
    parser.add_argument("--gold-min", type=float, default=50.0)
    parser.add_argument("--critical-hp", type=float, default=20.0)
    args = parser.parse_args()
    out_dir = args.out_dir or (args.session if args.session.is_dir() else args.session.parent) / "ppo_logits_export"
    result = export(
        args.session, out_dir, gold_min=args.gold_min,
        critical_hp=args.critical_hp, expected_match_id=args.expected_match_id,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
