"""Decision-level composition pivot reconstruction for read-only Viewer audits."""
from __future__ import annotations
from collections import Counter
from typing import Any, Iterable


def _identity(record: dict[str, Any]) -> dict[str, Any]:
    player, sequence, round_value, version = (
        record.get("player_id"), record.get("sequence"),
        record.get("round"), record.get("composition_version"),
    )
    match = record.get("match_id")
    valid = (
        type(player) is int and player >= 0
        and type(sequence) is int and sequence > 0
        and type(round_value) is int and round_value > 0
        and match is not None
        and type(version) is int and version > 0
    )
    return {"valid": valid, "match_id": match, "player_id": player,
            "sequence": sequence, "round": round_value, "composition_version": version}


def audit_composition_pivots(records: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Classify confirmed, candidate, canceled and inconclusive composition pivots."""
    pivots: list[dict[str, Any]] = []
    counts: Counter[str] = Counter()
    for record in records:
        if not isinstance(record, dict):
            continue
        diagnostics = record.get("diagnostics") or {}
        if not isinstance(diagnostics, dict):
            continue
        published = diagnostics.get("published_transition")
        plan = diagnostics.get("transition_plan") or {}
        decision = diagnostics.get("composition_decision") or {}
        published = published if isinstance(published, dict) else None
        plan = plan if isinstance(plan, dict) else {}
        decision = decision if isinstance(decision, dict) else {}
        if published is None and not (plan.get("from") or plan.get("to")):
            continue

        identity = _identity(record)
        source = ((published or {}).get("previous_composition_id") or plan.get("from"))
        target = ((published or {}).get("new_composition_id") or plan.get("to"))
        source_version = ((published or {}).get("previous_version")
                          if published else plan.get("expected_active_version"))
        target_version = (published or {}).get("new_version") if published else None
        stale = (record.get("stale") is True
                 or str(record.get("availability_status") or "").lower() == "stale")
        endpoints_valid = bool(source and target and str(source) != str(target))
        versions_valid = (
            type(source_version) is int and source_version > 0
            and (target_version is None or
                 (type(target_version) is int and target_version > source_version))
        )
        decision_name = str(decision.get("decision") or "").upper()
        if stale:
            status, reason = "inconclusive", (
                record.get("stale_reason") or record.get("availability_reason") or "snapshot_stale"
            )
        elif not identity["valid"]:
            status, reason = "inconclusive", "decision_identity_incomplete"
        elif not endpoints_valid:
            status, reason = "inconclusive", "source_or_destination_missing_or_identical"
        elif published and versions_valid:
            status, reason = "confirmed", (
                published.get("reason") or decision.get("reason") or "published_transition"
            )
        elif (not published and decision.get("approved") is False
              and decision_name in {"REJECT", "CANCEL", "CANCELED", "ABORT"}):
            status, reason = "canceled", decision.get("reason") or decision_name.lower()
        else:
            status, reason = "candidate", decision.get("reason") or "transition_plan_not_published"

        evidence = published or plan
        lineup = diagnostics.get("lineup_plan") or {}
        target_states = lineup.get("target_states") or []
        unit_availability = [
            {
                "champion_id": item.get("champion_id"),
                "availability": item.get("availability"),
                "copies_owned": item.get("copies_owned"),
                "copies_in_shop": item.get("copies_in_shop"),
                "affordable_shop_copies": item.get("affordable_shop_copies"),
                "pool_known": item.get("pool_known"),
                "pool_remaining": item.get("pool_remaining"),
                "owned": item.get("owned"), "selected": item.get("selected"),
                "deferred": item.get("deferred"), "deferred_reason": item.get("deferred_reason"),
            }
            for item in target_states if isinstance(item, dict)
        ]
        economy_evidence = ((diagnostics.get("evidence") or {}).get("economy") or {})
        economy_opportunity = {
            key: economy_evidence.get(key) for key in (
                "buy_xp_opportunity_cost", "reroll_with_target_opportunity_cost",
                "reroll_without_target_opportunity_cost", "buy_unit_opportunity_cost",
            ) if economy_evidence.get(key) is not None
        }
        pivots.append({
            "status": status, "reason": reason, "identity": identity,
            "source": source, "destination": target,
            "source_version": source_version, "destination_version": target_version,
            "source_unit_ids": evidence.get("removed_unit_ids") or evidence.get("sell_candidate_unit_ids") or [],
            "destination_unit_ids": evidence.get("added_unit_ids") or evidence.get("replaceable_unit_ids") or [],
            "shared_unit_ids": evidence.get("shared_unit_ids") or evidence.get("bridge_unit_ids") or [],
            "transition_cost": plan.get("transition_cost"),
            "estimated_gold_cost": plan.get("estimated_gold_cost"),
            "opportunity_cost": plan.get("opportunity_cost") or plan.get("estimated_opportunity_cost"),
            "opportunity_cost_status": (
                "available" if plan.get("opportunity_cost") is not None
                or plan.get("estimated_opportunity_cost") is not None else "unavailable"
            ),
            "economy_opportunity_cost_evidence": economy_opportunity,
            "unit_availability": unit_availability,
            "strategic_advantage": plan.get("strategic_advantage"),
            "confidence_not_probability": plan.get("confidence_not_probability"),
            "snapshot_status": record.get("availability_status") or ("stale" if stale else "available"),
            "snapshot_evidence_quality": {
                section: ((diagnostics.get("evidence") or {}).get(section) or {}).get("metadata")
                for section in ("economy", "board", "items")
            },
            "reversal": False,
        })

    # Reversals require exact player/match continuity and adjacent version lineage.
    last_confirmed: dict[tuple[Any, Any], dict[str, Any]] = {}
    for pivot in pivots:
        if pivot["status"] != "confirmed":
            continue
        identity = pivot["identity"]
        key = (identity["match_id"], identity["player_id"])
        previous = last_confirmed.get(key)
        if previous is not None:
            compatible = (
                identity["sequence"] > previous["identity"]["sequence"]
                and pivot["source_version"] == previous["destination_version"]
            )
            if compatible and (
                pivot["source"] == previous["destination"]
                and pivot["destination"] == previous["source"]
            ):
                pivot["reversal"] = True
                pivot["reversal_of_sequence"] = previous["identity"]["sequence"]
        last_confirmed[key] = pivot

    for pivot in pivots:
        counts["reversal" if pivot.get("reversal") else pivot["status"]] += 1
    return {
        "counts": dict(counts), "pivots": pivots,
        "confirmed_without_endpoints": sum(
            p["status"] == "confirmed" and not (p.get("source") and p.get("destination"))
            for p in pivots
        ),
        "interpretation": (
            "Confirmed requires a published transition, valid decision identity, endpoints "
            "and monotonic versions. Reversals are descriptive signals, not automatic errors."
        ),
    }
