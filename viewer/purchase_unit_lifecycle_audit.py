"""Read-only purchase, unit-lifecycle and opportunity-cost audit.

The audit uses only observed before/after snapshots and engine events. Missing
identity or economic evidence remains explicitly inconclusive; it is never
silently converted to zero. It does not change policy decisions or PPO inputs.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any, Iterable

SCHEMA_VERSION = 1
_LOCATIONS = ("shop", "bench", "board")


def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _occupied(unit: Any) -> bool:
    return isinstance(unit, dict) and unit.get("occupied", True) and bool(
        unit.get("champion_id") or unit.get("apiName") or unit.get("name")
    )


def _champion(unit: dict) -> str:
    return str(unit.get("champion_id") or unit.get("apiName") or unit.get("name") or "").strip()


def _units(state: dict):
    for location in _LOCATIONS:
        values = state.get(location)
        if not isinstance(values, list):
            continue
        slot = 0
        for row, value in enumerate(values):
            nested = value if isinstance(value, list) else [value]
            for col, unit in enumerate(nested):
                if _occupied(unit):
                    yield location, slot, row, col, unit
                slot += 1


def _identity(location: str, slot: int, unit: dict) -> tuple[str, str]:
    uuid = str(unit.get("uuid") or "").strip()
    if uuid:
        return "uuid", uuid
    # Slot-based fallback is intentionally weak: it cannot prove continuity
    # across a move, upgrade, or slot compaction.
    return "fallback", f"{_champion(unit).casefold()}|{int(unit.get('star', 1) or 1)}|{location}|{slot}"


def _snapshot(state: dict) -> tuple[dict, list[dict]]:
    indexed: dict[str, dict] = {}
    duplicates: list[dict] = []
    for location, slot, row, col, unit in _units(state):
        kind, value = _identity(location, slot, unit)
        key = f"{kind}:{value}"
        record = {
            "identity": value,
            "identity_kind": kind,
            "identity_quality": "stable_uuid" if kind == "uuid" else "slot_fallback",
            "champion": _champion(unit),
            "star": int(unit.get("star", 1) or 1),
            "location": location,
            "slot": slot,
            "row": row,
            "column": col,
            "cost": unit.get("cost"),
            "raw": unit,
        }
        if key in indexed:
            duplicates.append({"identity": value, "location": location, "slot": slot})
        else:
            indexed[key] = record
    return indexed, duplicates


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _action(payload: dict) -> tuple[str, list]:
    action = payload.get("action")
    if not isinstance(action, (list, tuple)):
        action = []
    name = str(payload.get("action_name") or "").upper()
    if not name and action:
        name = {0: "BUY", 1: "REROLL", 2: "BUY_XP", 3: "MOVE_BENCH",
                4: "MOVE_BOARD", 5: "SELL", 6: "PASS"}.get(action[0], "UNKNOWN")
    aliases = {"BUY_UNIT": "BUY", "REROLL_SHOP": "REROLL", "SELL_UNIT": "SELL",
               "BUY_EXPERIENCE": "BUY_XP"}
    return aliases.get(name, name), list(action)


def _event_evidence(payload: dict) -> list[dict]:
    values = payload.get("engine_events")
    if not isinstance(values, list):
        values = payload.get("events")
    if not isinstance(values, list):
        return []
    return [event for event in values if isinstance(event, dict)]


def audit_purchase_unit_lifecycle(entries: Iterable[dict], player: str, report: dict) -> None:
    """Append transaction reconciliation, unit transitions and opportunity cost."""
    transactions: list[dict] = []
    unit_timeline: list[dict] = []
    anomalies: list[dict] = []
    opportunity: list[dict] = []
    counts: Counter[str] = Counter()
    identity_quality_counts: Counter[str] = Counter()
    previous_by_uuid: dict[str, dict] = {}

    ordered = getattr(entries, "iter_sorted", None)
    source = ordered() if callable(ordered) else sorted(
        (item for item in entries if isinstance(item, dict)),
        key=lambda item: (item.get("sequence_id", 0), item.get("step", 0)),
    )

    for entry in source:
        if not isinstance(entry, dict) or entry.get("event_type") != "action":
            continue
        payload = _mapping(entry.get("payload"))
        name, action = _action(payload)
        if name not in {"BUY", "SELL", "BUY_XP", "REROLL", "MOVE_BENCH", "MOVE_BOARD"}:
            continue
        before = _mapping(payload.get("state_before"))
        after = _mapping(payload.get("state_after"))
        if not before or not after:
            counts["incomplete_snapshots"] += 1
            transactions.append({
                "step": entry.get("step"), "round": entry.get("round"),
                "action": name, "status": "inconclusive",
                "reason": "before_or_after_snapshot_missing",
                "economic_reconciliation": "unavailable",
            })
            continue

        before_units, before_duplicates = _snapshot(before)
        after_units, after_duplicates = _snapshot(after)
        identity_quality_counts["stable_uuid"] += sum(1 for key in before_units if key.startswith("uuid:"))
        identity_quality_counts["stable_uuid"] += sum(1 for key in after_units if key.startswith("uuid:"))
        identity_quality_counts["slot_fallback"] += sum(1 for key in before_units if key.startswith("fallback:"))
        identity_quality_counts["slot_fallback"] += sum(1 for key in after_units if key.startswith("fallback:"))
        for duplicate in before_duplicates + after_duplicates:
            anomalies.append({
                "code": "DUPLICATE_UNIT_IDENTITY", "step": entry.get("step"),
                "round": entry.get("round"), "evidence": duplicate,
            })

        before_uuid = {key[4:]: value for key, value in before_units.items() if key.startswith("uuid:")}
        after_uuid = {key[4:]: value for key, value in after_units.items() if key.startswith("uuid:")}
        sold_uuid_for_action = None
        if name == "SELL" and len(action) > 2:
            sell_slot = int(action[2]) if str(action[2]).lstrip("-").isdigit() else -1
            bench_before = before.get("bench") if isinstance(before.get("bench"), list) else []
            sold_candidate = bench_before[sell_slot] if 0 <= sell_slot < len(bench_before) else None
            if isinstance(sold_candidate, dict):
                sold_uuid_for_action = str(sold_candidate.get("uuid") or "") or None
        for uuid, unit in before_uuid.items():
            if unit["location"] not in {"bench", "board"}:
                continue
            if uuid not in after_uuid and uuid == sold_uuid_for_action:
                unit_timeline.append({
                    "step": entry.get("step"), "round": entry.get("round"),
                    "event": "sold", "uuid": uuid, "champion": unit["champion"],
                    "from": unit["location"], "identity_quality": "stable_uuid",
                })
            elif uuid not in after_uuid:
                # A disappearance is only unexplained if no matching champion
                # appears at a higher star; that can represent an upgrade merge.
                merged = any(
                    candidate["champion"] == unit["champion"]
                    and candidate["star"] > unit["star"]
                    and candidate["location"] in {"bench", "board"}
                    for candidate in after_units.values()
                )
                if not merged:
                    unit_timeline.append({
                        "step": entry.get("step"), "round": entry.get("round"),
                        "event": "disappeared", "uuid": uuid,
                        "champion": unit["champion"], "from": unit["location"],
                        "identity_quality": "stable_uuid",
                        "explanation": "not_observed_in_after_snapshot",
                    })
                    anomalies.append({
                        "code": "UNIT_DISAPPEARED_WITHOUT_EXPLANATION",
                        "step": entry.get("step"), "round": entry.get("round"),
                        "uuid": uuid, "champion": unit["champion"],
                    })
        for key, unit in before_units.items():
            if key.startswith("fallback:") and key not in after_units:
                unit_timeline.append({
                    "step": entry.get("step"), "round": entry.get("round"),
                    "event": "fallback_identity_disappeared", "identity": unit["identity"],
                    "champion": unit["champion"], "from": unit["location"],
                    "identity_quality": "slot_fallback",
                    "explanation": "slot_based_identity_cannot_prove_continuity",
                })
        for key, unit in after_units.items():
            if key.startswith("fallback:") and key not in before_units:
                unit_timeline.append({
                    "step": entry.get("step"), "round": entry.get("round"),
                    "event": "fallback_identity_appeared", "identity": unit["identity"],
                    "champion": unit["champion"], "to": unit["location"],
                    "identity_quality": "slot_fallback",
                })
        for uuid, unit in after_uuid.items():
            if unit["location"] not in {"bench", "board"}:
                continue
            old = before_uuid.get(uuid)
            if old is None:
                unit_timeline.append({
                    "step": entry.get("step"), "round": entry.get("round"),
                    "event": "acquired_or_entered_observation", "uuid": uuid,
                    "champion": unit["champion"], "to": unit["location"],
                    "identity_quality": "stable_uuid",
                })
                if name != "BUY" and not any(
                    candidate["champion"] == unit["champion"]
                    and candidate["star"] > unit["star"]
                    and candidate["location"] in {"bench", "board"}
                    for candidate in before_units.values()
                ):
                    anomalies.append({
                        "code": "UNIT_APPEARED_WITHOUT_OBSERVED_ORIGIN",
                        "step": entry.get("step"), "round": entry.get("round"),
                        "uuid": uuid, "champion": unit["champion"],
                        "action": name,
                    })
            elif old["location"] != unit["location"] or old["slot"] != unit["slot"]:
                unit_timeline.append({
                    "step": entry.get("step"), "round": entry.get("round"),
                    "event": "moved", "uuid": uuid, "champion": unit["champion"],
                    "from": {"location": old["location"], "slot": old["slot"]},
                    "to": {"location": unit["location"], "slot": unit["slot"]},
                    "identity_quality": "stable_uuid",
                })
            if old and old["star"] != unit["star"]:
                if unit["star"] < old["star"]:
                    anomalies.append({
                        "code": "UNIT_STAR_REGRESSION", "step": entry.get("step"),
                        "round": entry.get("round"), "uuid": uuid,
                        "from_star": old["star"], "to_star": unit["star"],
                    })
                unit_timeline.append({
                    "step": entry.get("step"), "round": entry.get("round"),
                    "event": "star_changed", "uuid": uuid, "champion": unit["champion"],
                    "from_star": old["star"], "to_star": unit["star"],
                    "identity_quality": "stable_uuid",
                })

        gold_before = _number(before.get("gold"))
        gold_after = _number(after.get("gold"))
        gold_delta = (gold_before - gold_after) if gold_before is not None and gold_after is not None else None
        xp_before, xp_after = _number(before.get("xp")), _number(after.get("xp"))
        level_before, level_after = _number(before.get("level")), _number(after.get("level"))
        expected_cost = None
        expected_recovery = None
        target_champion = None
        target_uuid = None
        target_star = None
        execution = "unresolved"
        reason = None

        if name == "BUY":
            slot = int(action[1]) if len(action) > 1 and str(action[1]).lstrip("-").isdigit() else -1
            shop = before.get("shop") if isinstance(before.get("shop"), list) else []
            offer = shop[slot] if 0 <= slot < len(shop) and isinstance(shop[slot], dict) else {}
            target_champion = _champion(offer) if _occupied(offer) else None
            expected_cost = _number(offer.get("cost")) if target_champion else None
            acquired = [
                item for key, item in after_units.items()
                if item["location"] in {"bench", "board"}
                and (key not in before_units or before_units[key]["location"] == "shop")
                and (target_champion is None or item["champion"] == target_champion)
            ]
            if len(acquired) == 1:
                execution = "executed"
                target_uuid = acquired[0]["identity"] if acquired[0]["identity_kind"] == "uuid" else None
                target_star = acquired[0]["star"]
            elif not acquired and gold_before is not None and gold_after is not None and gold_before == gold_after:
                execution, reason = "failed_or_rolled_back", "no_unit_delta_and_no_gold_charge"
            elif not acquired:
                execution, reason = "inconclusive", "purchase_not_observable_in_after_snapshot"
            else:
                execution, reason = "ambiguous", "multiple_matching_acquisitions"
        elif name == "SELL":
            slot = int(action[2]) if len(action) > 2 and str(action[2]).lstrip("-").isdigit() else -1
            bench = before.get("bench") if isinstance(before.get("bench"), list) else []
            sold = bench[slot] if 0 <= slot < len(bench) and isinstance(bench[slot], dict) else {}
            target_champion = _champion(sold) if _occupied(sold) else None
            target_uuid = str(sold.get("uuid") or "") or None
            target_star = int(sold.get("star", 1) or 1) if target_champion else None
            expected_recovery = _number(
                _mapping(payload.get("economic_diagnostics")).get("sale_proceeds")
            )
            disappeared = [
                item for key, item in before_units.items()
                if key not in after_units and item["location"] in {"bench", "board"}
                and (target_uuid is None or item["identity"] == target_uuid)
                and (target_champion is None or item["champion"] == target_champion)
            ]
            execution = "executed" if len(disappeared) == 1 else (
                "inconclusive" if not disappeared else "ambiguous"
            )
            reason = None if execution == "executed" else "sold_unit_transition_not_uniquely_observed"
        elif name == "BUY_XP":
            expected_cost = 4.0
            execution = "executed" if (
                xp_before is not None and xp_after is not None and xp_after > xp_before
                or level_before is not None and level_after is not None and level_after > level_before
            ) else "failed_or_rolled_back"
        elif name == "REROLL":
            expected_cost = 2.0
            before_shop = before.get("shop")
            after_shop = after.get("shop")
            execution = "executed" if isinstance(before_shop, list) and isinstance(after_shop, list) and before_shop != after_shop else "inconclusive"
            if execution == "inconclusive":
                reason = "shop_transition_not_observable"

        elif name in {"MOVE_BENCH", "MOVE_BOARD"}:
            moved = any(
                key in after_units
                and before_units[key]["location"] in {"bench", "board"}
                and after_units[key]["location"] in {"bench", "board"}
                and (
                    before_units[key]["location"] != after_units[key]["location"]
                    or before_units[key]["slot"] != after_units[key]["slot"]
                )
                for key in before_units if key.startswith("uuid:")
            )
            execution = "executed" if moved else "inconclusive"
            if not moved:
                reason = "unit_move_not_observable_by_stable_uuid"

        rollback_events = [
            event for event in _event_evidence(payload)
            if any(token in str(event.get("event_type") or event.get("type") or "").casefold()
                   for token in ("rollback", "revert"))
        ]
        if rollback_events:
            execution, reason = "rolled_back", "explicit_engine_rollback_event"
        if rollback_events and gold_delta == 0:
            reconciliation = "rolled_back_no_net_charge"
        elif rollback_events:
            reconciliation = "rolled_back_economic_state_review"
        elif expected_cost is not None and gold_delta is not None:
            reconciliation = "matched" if abs(gold_delta - expected_cost) < 1e-6 else "mismatch"
        elif name == "SELL" and expected_recovery is not None and gold_delta is not None and execution == "executed":
            observed_recovery = -gold_delta
            reconciliation = "matched" if abs(observed_recovery - expected_recovery) < 1e-6 else "mismatch"
        elif name == "SELL" and gold_delta is not None and execution == "executed":
            reconciliation = "observed_proceeds"
        else:
            reconciliation = "unavailable"
        if reconciliation == "mismatch":
            anomalies.append({
                "code": "GOLD_RECONCILIATION_MISMATCH", "step": entry.get("step"),
                "round": entry.get("round"), "action": name,
                "expected_gold_delta": expected_cost, "observed_gold_delta": gold_delta,
                "expected_gold_recovery": expected_recovery,
                "observed_gold_recovery": -gold_delta if name == "SELL" and gold_delta is not None else None,
            })

        if execution == "executed":
            counts[f"{name.lower()}_executed"] += 1
        elif execution == "rolled_back":
            counts[f"{name.lower()}_rolled_back"] += 1
        elif execution == "failed_or_rolled_back":
            counts[f"{name.lower()}_failed_or_rolled_back"] += 1
        else:
            counts[f"{name.lower()}_inconclusive"] += 1
        transaction = {
            "step": entry.get("step"), "sequence_id": entry.get("sequence_id"),
            "round": entry.get("round"), "action": name, "attempted": True,
            "executed": execution == "executed", "status": execution, "reason": reason,
            "target": {"champion": target_champion, "uuid": target_uuid, "star": target_star,
                       "identity_quality": "stable_uuid" if target_uuid else "slot_fallback" if target_champion else "unavailable"},
            "expected_cost": expected_cost, "expected_recovery": expected_recovery,
            "observed_gold_delta": gold_delta,
            "observed_gold_recovery": -gold_delta if name == "SELL" and gold_delta is not None else None,
            "economic_reconciliation": reconciliation,
            "gold_before": gold_before, "gold_after": gold_after,
            "xp_before": xp_before, "xp_after": xp_after,
            "level_before": level_before, "level_after": level_after,
            "bench_after": [
                {
                    "champion": _champion(unit), "uuid": str(unit.get("uuid") or "") or None,
                    "star": int(unit.get("star", 1) or 1),
                    "identity_quality": "stable_uuid" if unit.get("uuid") else "slot_fallback",
                }
                for unit in (after.get("bench") if isinstance(after.get("bench"), list) else [])
                if _occupied(unit)
            ],
            "source_event_evidence": _event_evidence(payload),
        }
        transactions.append(transaction)

        if execution == "executed":
            interest_before = _number(before.get("interest_if_resolved_now"))
            interest_after = _number(after.get("interest_if_resolved_now"))
            interest_delta = (
                interest_before - interest_after
                if interest_before is not None and interest_after is not None else None
            )
            opportunity.append({
                "step": entry.get("step"), "round": entry.get("round"),
                "action": name, "realized_gold_spent": max(0.0, gold_delta) if gold_delta is not None else None,
                "realized_gold_recovered": max(0.0, -gold_delta) if name == "SELL" and gold_delta is not None else None,
                "observed_interest_loss": max(0.0, interest_delta) if interest_delta is not None else None,
                "xp_delta": xp_after - xp_before if xp_before is not None and xp_after is not None else None,
                "level_delta": level_after - level_before if level_before is not None and level_after is not None else None,
                "reroll_cost": expected_cost if name == "REROLL" else None,
                "bench_occupied_before": sum(1 for unit in before.get("bench", []) if _occupied(unit)) if isinstance(before.get("bench"), list) else None,
                "bench_occupied_after": sum(1 for unit in after.get("bench", []) if _occupied(unit)) if isinstance(after.get("bench"), list) else None,
                "shop_offer_count": sum(1 for unit in before.get("shop", []) if _occupied(unit)) if isinstance(before.get("shop"), list) else None,
                "shop_alternatives_observed": [
                    {"champion": _champion(unit), "cost": _number(unit.get("cost")),
                     "star": int(unit.get("star", 1) or 1)}
                    for slot, unit in enumerate(before.get("shop", []))
                    if isinstance(before.get("shop"), list) and slot != (
                        int(action[1]) if name == "BUY" and len(action) > 1
                        and str(action[1]).lstrip("-").isdigit() else -1
                    ) and _occupied(unit)
                ] if isinstance(before.get("shop"), list) else None,
                "components_before": before.get("item_components", before.get("components", before.get("item_inventory"))),
                "components_after": after.get("item_components", after.get("components", after.get("item_inventory"))),
                "alternative_evidence": (
                    "shop alternatives captured in before snapshot"
                    if name in {"BUY", "REROLL"} and isinstance(before.get("shop"), list)
                    else "not_observed"
                ),
                "potential_cost": None,
                "hypothesis": None,
                "uncertainty": (
                    "observed" if gold_delta is not None else "economic_delta_unavailable"
                ),
            })

    purchase_metrics = _mapping(report.get("purchase_sequence_metrics", {}).get(player))
    purchase_sale_correlation = {
        key: purchase_metrics.get(key)
        for key in (
            "buys", "sells", "reversed_1", "reversed_2", "reversed_4",
            "net_gold_lost_reversed", "classified_sales",
            "ambiguous_identity_sales", "sales_requiring_review",
            "sales_with_demonstrated_compensation",
        )
        if key in purchase_metrics
    }
    report.setdefault("purchase_unit_lifecycle", {})[player] = {
        "schema_version": SCHEMA_VERSION,
        "transaction_counts": dict(sorted(counts.items())),
        "transactions": transactions,
        "purchase_sale_correlation": purchase_sale_correlation,
        "unit_timeline": unit_timeline,
        "opportunity_cost": opportunity,
        "anomalies": anomalies,
        "quality": {
            "uuid_identity_records": identity_quality_counts["stable_uuid"],
            "fallback_identity_records": identity_quality_counts["slot_fallback"],
            "missing_snapshot_transactions": counts["incomplete_snapshots"],
            "limitations": [
                "slot fallback is not stable across moves or compaction",
                "failed and rolled-back actions are grouped unless an explicit engine event distinguishes them",
                "potential opportunity cost is not estimated without observed alternatives and explicit assumptions",
                "a disappearance is an anomaly candidate, not proof of a lost unit",
            ],
        },
    }
