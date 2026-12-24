"""Evidence-bounded offline audit of unit upgrade opportunity and purchase churn."""
from collections import defaultdict
from collections.abc import Mapping, Sequence


def _units(state, area):
    rows = state.get(area, []) if isinstance(state, Mapping) else []
    return [row for row in rows if isinstance(row, Mapping) and row.get("occupied", True)
            and row.get("champion_id", row.get("name")) is not None]


def _identity(unit):
    uuid = unit.get("uuid")
    if isinstance(uuid, str) and uuid.strip():
        return ("uuid", uuid.strip())
    name = unit.get("champion_id", unit.get("name"))
    return ("fallback", str(name), unit.get("star"), unit.get("cost")) if name is not None else None


def _star(unit):
    value = unit.get("star")
    return value if isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 3 else None


def _opportunity(state, champion_id):
    owned = [u for area in ("board", "bench") for u in _units(state, area)
             if str(u.get("champion_id", u.get("name"))) == str(champion_id)]
    shop = [u for u in _units(state, "shop")
            if str(u.get("champion_id", u.get("name"))) == str(champion_id)]
    stars = [_star(u) for u in owned]
    if not owned or any(s is None for s in stars):
        return {"status": "inconclusive", "owned_copies": len(owned), "shop_copies": len(shop),
                "star_tiers": stars, "upgrade_available": None}
    counts, shop_counts = defaultdict(int), defaultdict(int)
    for unit in owned:
        counts[_star(unit)] += 1
    for unit in shop:
        tier = _star(unit)
        if tier is not None:
            shop_counts[tier] += 1
    # Shop offers are potential acquisitions, never counted as owned copies.
    possible = any(counts[tier] >= 3 or counts[tier] + shop_counts[tier] >= 3 for tier in (1, 2))
    if max(stars) >= 3:
        possible = False
    return {"status": "observed", "owned_copies": len(owned), "shop_copies": len(shop),
            "star_tiers": stars, "upgrade_available": bool(possible),
            "upgrade_reason": "three_same_tier_owned_or_shop_reachable" if possible else "insufficient_or_max_star"}


def audit_upgrade_opportunities(events):
    """Analyze action snapshots; never treat heuristic execution as a PPO decision."""
    if not isinstance(events, Sequence) or isinstance(events, (str, bytes)):
        raise TypeError("events must be a sequence")
    rows, transactions, anomalies, exact_decision_ids = [], [], [], set()
    for index, event in enumerate(events):
        if not isinstance(event, Mapping):
            anomalies.append({"index": index, "code": "INVALID_EVENT"})
            continue
        payload = event.get("payload", event)
        before, after, action = payload.get("state_before"), payload.get("state_after"), payload.get("action")
        if not isinstance(before, Mapping) or not isinstance(after, Mapping) or not isinstance(action, Sequence):
            rows.append({"index": index, "status": "inconclusive", "reason": "snapshot_or_action_missing"})
            continue
        action_type = action[0] if action else None
        decision_id = payload.get("player_decision_sequence", event.get("player_decision_sequence"))
        source = payload.get("action_source", event.get("action_source", "unknown"))
        if source == "policy" and decision_id is not None:
            exact_decision_ids.add(decision_id)
        before_units = {_identity(unit): unit for area in ("board", "bench") for unit in _units(before, area)}
        after_units = {_identity(unit): unit for area in ("board", "bench") for unit in _units(after, area)}
        changed = []
        for ident in before_units.keys() & after_units.keys():
            old, new = before_units[ident], after_units[ident]
            if _star(old) and _star(new) and _star(new) > _star(old):
                changed.append({"identity": ident, "from_star": _star(old), "to_star": _star(new)})
        champ = payload.get("champion_id")
        if champ is None and action_type == 0:
            slot = action[1] if len(action) > 1 else None
            shop_rows = before.get("shop", [])
            if isinstance(slot, int) and isinstance(shop_rows, Sequence) and 0 <= slot < len(shop_rows):
                offer = shop_rows[slot]
                if isinstance(offer, Mapping) and offer.get("occupied", True):
                    champ = offer.get("champion_id", offer.get("name"))
        opportunity = _opportunity(before, champ) if champ is not None else {"status": "inconclusive", "upgrade_available": None}
        rows.append({"index": index, "decision_sequence": decision_id, "action_source": source,
                     "action_type": action_type, "champion_id": champ, "upgrade_opportunity": opportunity,
                     "observed_star_changes": changed, "snapshot_complete": True})
        transactions.append({"index": index, "action_type": action_type, "champion_id": champ,
                             "decision_sequence": decision_id, "action_source": source,
                             "status": "upgrade_observed" if changed else "no_upgrade_observed",
                             "upgrade_opportunity_before": opportunity})
    return {"events": rows, "transactions": transactions, "anomalies": anomalies,
            "quality": {"event_count": len(events), "snapshot_complete": sum(r.get("snapshot_complete", False) for r in rows),
                        "inconclusive_count": sum(r.get("status") == "inconclusive" for r in rows),
                        "exact_policy_decisions": len(exact_decision_ids)},
            "interpretation": "No upgrade or repeated transaction is labeled harmful without opportunity, identity, and before/after evidence."}
