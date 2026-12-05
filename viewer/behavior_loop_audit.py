"""Read-only detection of repetitive and counterproductive decision patterns.

Findings distinguish direct observations from hypotheses. No policy, mask, or
reward is modified; missing evidence remains unavailable rather than zero.
"""
from __future__ import annotations

from collections import Counter, deque
from typing import Any, Iterable

SCHEMA_VERSION = 1
PATTERN_CATALOG_VERSION = "1.0.0"

_ACTION_ALIASES = {
    "BUY": "BUY", "BUY_UNIT": "BUY", "BUY_XP": "BUY_XP",
    "BUY_EXPERIENCE": "BUY_XP", "REROLL": "REROLL",
    "REROLL_SHOP": "REROLL", "SELL": "SELL",
    "SELL_UNIT": "SELL", "MOVE": "MOVE", "MOVE_BOARD": "MOVE",
    "MOVE_BENCH": "MOVE", "DEPLOY_OR_MOVE": "MOVE",
    "PASS": "HOLD", "HOLD": "HOLD", "NONE": "HOLD",
}
CATALOG = {
    "REPEATED_NO_STATE_CHANGE": "Ação repetida sem mudança observável no estado.",
    "RECURRING_TACTICAL_STATE": "Estado tático reaparece após sequência de ações.",
    "BUY_SELL_REBUY": "Compra, venda e recompra da mesma unidade na janela.",
    "REROLL_WITHOUT_BOARD_PROGRESS": "Rerolls repetidos sem progresso observável no tabuleiro.",
    "XP_REROLL_ALTERNATION": "Alternância repetida entre investimento em XP e reroll.",
    "COMPOSITION_PIVOT_WITHOUT_GAIN": "Mudanças frequentes de direção sem ganho mensurável.",
    "UNIT_LOCATION_OSCILLATION": "A mesma unidade alterna repetidamente entre tabuleiro e banco.",
    "LOW_VIABILITY_PLAN_PERSISTENCE": "Plano explicitamente inviável persiste sem nova evidência de suporte.",
    "COMPOSITION_PIVOT_WITHOUT_NEW_EVIDENCE": "Pivots repetidos sem mudança na evidência estratégica observada.",
}


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _units(state: dict, location: str) -> list[tuple[int, dict]]:
    values = state.get(location)
    if not isinstance(values, list):
        return []
    result = []
    slot = 0
    for row in values:
        nested = row if isinstance(row, list) else [row]
        for unit in nested:
            if isinstance(unit, dict) and unit.get("occupied", True) and (
                unit.get("champion_id") or unit.get("apiName") or unit.get("name")
            ):
                result.append((slot, unit))
            slot += 1
    return result


def _champion(unit: dict) -> str:
    return str(unit.get("champion_id") or unit.get("apiName") or unit.get("name") or "").strip()


def _unit_key(unit: dict, location: str, slot: int) -> str:
    uuid = str(unit.get("uuid") or "").strip()
    if uuid:
        return "uuid:" + uuid
    return f"fallback:{_champion(unit).casefold()}:{int(unit.get('star', 1) or 1)}:{location}:{slot}"


def _freeze(value: Any) -> Any:
    """Create a deterministic, hashable representation of JSON-like state."""
    if isinstance(value, dict):
        return tuple(sorted((str(key), _freeze(item)) for key, item in value.items()))
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return repr(value)


def _unit_signature(unit: dict) -> tuple:
    # Include decision-relevant unit data instead of only champion/star identity.
    fields = (
        "uuid", "champion_id", "apiName", "name", "star", "tier",
        "items", "itemNames", "item_ids", "traits", "chosen", "equipped_items",
    )
    return tuple((key, _freeze(unit.get(key))) for key in fields if key in unit)


def _board_signature(state: dict) -> tuple | None:
    # An absent collection is unknown, not an observed empty board/bench.
    if not isinstance(state.get("board"), list) or not isinstance(state.get("bench"), list):
        return None
    values = []
    for location in ("board", "bench"):
        for slot, unit in _units(state, location):
            values.append((location, slot, _unit_key(unit, location, slot), _unit_signature(unit)))
    return tuple(values)


def _unit_locations(state: dict) -> dict[str, tuple[str, str]]:
    """Return stable unit identity -> (location, identity confidence)."""
    result = {}
    for location in ("board", "bench"):
        for slot, unit in _units(state, location):
            uuid = str(unit.get("uuid") or "").strip()
            if uuid:
                key, confidence = "uuid:" + uuid, "high"
            else:
                key = "fallback:" + _champion(unit).casefold() + ":" + str(int(unit.get("star", 1) or 1))
                confidence = "low"
            result[key] = (location, confidence)
    return result


def _planner_viability(payload: dict, state: dict) -> tuple[bool | None, str | None]:
    """Read only explicit viability fields; never infer viability from scores."""
    economic = _dict(payload.get("economic_diagnostics"))
    candidates = [_dict(payload.get("strategic_planner")),
                  _dict(payload.get("planner_diagnostics")),
                  _dict(payload.get("strategic_planner_shadow")),
                  _dict(payload.get("shadow")),
                  _dict(payload.get("strategic_snapshot_after")),
                  _dict(economic.get("strategic_snapshot_after")), state]
    for candidate in candidates:
        for key in ("current_direction_viable", "direction_viable", "plan_viable"):
            if isinstance(candidate.get(key), bool):
                plan = (candidate.get("current_direction") or
                        candidate.get("strategic_committed_direction") or
                        candidate.get("strategy") or state.get("comp_direction") or
                        state.get("composition_direction") or "unknown")
                return candidate[key], str(plan)
        decision = _dict(candidate.get("decision"))
        for key in ("current_direction_viable", "direction_viable", "plan_viable"):
            if isinstance(decision.get(key), bool):
                plan = (decision.get("current_direction") or
                        decision.get("strategic_committed_direction") or
                        state.get("comp_direction") or state.get("composition_direction") or "unknown")
                return decision[key], str(plan)
    return None, None


def _shop_signature(state: dict) -> tuple | None:
    shop = state.get("shop")
    if not isinstance(shop, list):
        return None
    return tuple(
        (_champion(unit).casefold(), int(unit.get("star", 1) or 1), _number(unit.get("cost")),
         _freeze({key: unit.get(key) for key in ("items", "itemNames", "traits") if key in unit}))
        if isinstance(unit, dict) and unit.get("occupied", True) else None
        for unit in shop
    )


def _tactical_signature(state: dict) -> tuple | None:
    board = _board_signature(state)
    direction = state.get("comp_direction", state.get("composition_direction"))
    level = _number(state.get("level"))
    if board is None or direction is None or level is None:
        return None
    return (
        board, str(direction).casefold(),
        str(state.get("comp_focus") or state.get("composition_focus") or "").casefold(),
        level,
        _freeze(state.get("active_traits")),
    )


def _decision_state_signature(state: dict) -> tuple | None:
    tactical = _tactical_signature(state)
    gold, xp, shop = _number(state.get("gold")), _number(state.get("xp")), _shop_signature(state)
    if tactical is None or gold is None or xp is None or shop is None:
        return None
    return (
        tactical, gold, xp, shop,
        _number(state.get("hp")), _number(state.get("win_streak")),
        _number(state.get("loss_streak")),
    )


def _board_power(state: dict) -> float | None:
    for key in ("board_strength", "board_power", "team_strength"):
        value = _number(state.get(key))
        if value is not None:
            return value
    board = state.get("board")
    if not isinstance(board, list):
        return None
    units = _units(state, "board")
    impacts = [_number(unit.get("impact")) for _, unit in units]
    # Empty is a known zero only when the board collection itself was recorded.
    if not units:
        return 0.0
    if any(value is None for value in impacts):
        return None
    return sum(impacts)


def _progress(before: dict, after: dict) -> dict:
    before_board, after_board = before.get("board"), after.get("board")
    before_units = _units(before, "board") if isinstance(before_board, list) else None
    after_units = _units(after, "board") if isinstance(after_board, list) else None
    before_power, after_power = _board_power(before), _board_power(after)
    before_traits, after_traits = before.get("active_traits"), after.get("active_traits")
    trait_delta = None
    if isinstance(before_traits, dict) and isinstance(after_traits, dict):
        try:
            trait_delta = sum(float(v) for v in after_traits.values()) - sum(float(v) for v in before_traits.values())
        except (TypeError, ValueError):
            trait_delta = None
    before_stars = after_stars = None
    if before_units is not None and after_units is not None:
        try:
            before_stars = sum(int(u.get("star", 1) or 1) for _, u in before_units)
            after_stars = sum(int(u.get("star", 1) or 1) for _, u in after_units)
        except (TypeError, ValueError):
            before_stars = after_stars = None
    before_level, after_level = _number(before.get("level")), _number(after.get("level"))
    before_gold, after_gold = _number(before.get("gold")), _number(after.get("gold"))
    return {
        "board_power_delta": after_power - before_power if before_power is not None and after_power is not None else None,
        "board_unit_delta": len(after_units) - len(before_units) if before_units is not None and after_units is not None else None,
        "board_star_sum_delta": after_stars - before_stars if before_stars is not None and after_stars is not None else None,
        "level_delta": after_level - before_level if before_level is not None and after_level is not None else None,
        "gold_delta": after_gold - before_gold if before_gold is not None and after_gold is not None else None,
        "synergy_count_delta": trait_delta,
    }


def _has_observable_board_metrics(progress: dict) -> bool:
    return any(progress.get(key) is not None for key in (
        "board_power_delta", "board_unit_delta", "board_star_sum_delta", "synergy_count_delta"
    ))


def _has_measurable_gain(progress: dict) -> bool:
    return any(
        isinstance(progress.get(key), (int, float)) and not isinstance(progress.get(key), bool)
        and progress[key] > 0
        for key in ("board_power_delta", "board_unit_delta", "board_star_sum_delta", "level_delta", "synergy_count_delta")
    )


def _action_name(entry: dict) -> str:
    payload = _dict(entry.get("payload"))
    raw = payload.get("action_name")
    if not raw:
        action = payload.get("action") or []
        raw = {0: "BUY", 1: "REROLL", 2: "BUY_XP", 3: "MOVE", 4: "MOVE", 5: "SELL", 6: "HOLD"}.get(
            action[0] if action else None, "UNKNOWN"
        )
    return _ACTION_ALIASES.get(str(raw).upper(), str(raw).upper())


def _record_ref(entry: dict, player: str, action: str) -> dict:
    payload = _dict(entry.get("payload"))
    return {
        "player": player, "step": entry.get("step"), "sequence_id": entry.get("sequence_id"),
        "round": entry.get("round"), "timestamp": entry.get("timestamp"),
        "action": action, "source_file": entry.get("source_file"),
        "player_decision_sequence": payload.get("player_decision_sequence"),
    }


def _correlation(entry: dict) -> dict:
    payload = _dict(entry.get("payload"))
    context = _dict(payload.get("decision_context"))
    return {
        "evaluator": payload.get("action_evaluator") or payload.get("evaluator_diagnostics"),
        "planner": payload.get("strategic_planner") or payload.get("planner_diagnostics"),
        "economic_controller": payload.get("economic_diagnostics"),
        "mask": payload.get("action_mask_before") or payload.get("legal_action_audit"),
        "reward": payload.get("reward"),
        "reward_components": payload.get("reward_components") or payload.get("reward_channels"),
        "decision_context": {
            key: context.get(key) for key in (
                "hp", "level", "gold", "xp", "board_power", "composition_direction",
                "composition_focus", "strategy", "strategy_reason",
            ) if context.get(key) is not None
        },
    }


def _alert(code: str, severity: str, classification: str, evidence: list[dict],
           explanation: str, *, confidence: str, realized_cost: float | None = None) -> dict:
    steps = [item.get("step") for item in evidence if isinstance(item.get("step"), int)]
    duration = max(steps) - min(steps) if len(steps) >= 2 else 0
    severity_score = 0
    if len(evidence) >= 3:
        severity_score += 1
    if len(evidence) >= 4:
        severity_score += 1
    if duration >= 6:
        severity_score += 1
    if realized_cost is not None and realized_cost >= 5:
        severity_score += 1
    if realized_cost is not None and realized_cost >= 10:
        severity_score += 1
    if confidence == "high":
        severity_score += 1
    elif confidence == "low":
        severity_score -= 1
    if classification == "observation":
        severity_score += 1
    score_severity = (
        "CRITICAL" if severity_score >= 5 else
        "HIGH" if severity_score >= 3 else
        "MEDIUM" if severity_score >= 1 else "LOW"
    )
    severity_rank = {"LOW": 0, "MEDIUM": 1, "HIGH": 2, "CRITICAL": 3}
    requested = str(severity).upper()
    derived_severity = max(
        (score_severity, requested if requested in severity_rank else "LOW"),
        key=lambda value: severity_rank[value],
    )
    return {
        "code": code, "catalog_version": PATTERN_CATALOG_VERSION,
        "severity": derived_severity, "severity_hint": derived_severity,
        "severity_requested": requested,
        "severity_score": severity_score,
        "severity_factors": {
            "frequency": len(evidence), "duration_steps": duration,
            "realized_cost": realized_cost, "confidence": confidence,
            "classification": classification,
        },
        "classification": classification,
        "confidence": confidence, "explanation": explanation,
        "evidence": evidence, "window": {
            "first_step": evidence[0].get("step") if evidence else None,
            "last_step": evidence[-1].get("step") if evidence else None,
            "event_count": len(evidence),
        },
        "realized_cost": realized_cost,
        "hypothesis": classification == "hypothesis",
        "conclusion": classification == "observation",
    }


def audit_behavior_loops(
    entries: Iterable[dict], player: str, report: dict, *, window: int = 8
) -> dict:
    """Analyze action windows; retain compact event evidence, not full snapshots."""
    alerts: list[dict] = []
    counts: Counter[str] = Counter()
    action_counts: Counter[str] = Counter()
    round_counts: Counter[str] = Counter()
    round_action_counts: dict[str, Counter[str]] = {}
    recent: deque[dict] = deque(maxlen=max(4, window))
    processed = 0
    missing_snapshots = 0
    state_visits: dict[tuple, deque[dict]] = {}
    comp_changes: deque[dict] = deque(maxlen=max(4, window))
    previous_direction = None
    reroll_streak: list[dict] = []
    recent_actions: deque[dict] = deque(maxlen=4)
    buy_sell: dict[str, deque[dict]] = {}
    no_change_streak: deque[dict] = deque(maxlen=3)
    reroll_alert_emitted = False
    unit_location_history: dict[str, deque[dict]] = {}
    low_viability_streak: deque[dict] = deque(maxlen=max(3, window))

    def emit(item: dict) -> None:
        alerts.append(item)
        counts[item["code"]] += 1

    for entry in entries:
        if not isinstance(entry, dict) or entry.get("event_type") != "action":
            continue
        payload = _dict(entry.get("payload"))
        before = _dict(payload.get("state_before"))
        after = _dict(payload.get("state_after"))
        if not before or not after:
            missing_snapshots += 1
            # Missing records break consecutive-action episodes; never bridge a gap.
            no_change_streak.clear()
            reroll_streak.clear()
            reroll_alert_emitted = False
            recent_actions.clear()
            comp_changes.clear()
            low_viability_streak.clear()
            continue
        processed += 1
        action = _action_name(entry)
        if action not in {"BUY", "SELL", "BUY_XP", "REROLL", "MOVE", "HOLD"}:
            continue
        action_counts[action] += 1
        rnd = str(entry.get("round") or "?")
        round_counts[rnd] += 1
        round_action_counts.setdefault(rnd, Counter())[action] += 1
        progress = _progress(before, after)
        evidence = _record_ref(entry, player, action)
        evidence.update({
            "progress": progress,
            "correlation": _correlation(entry),
            "before_signature": repr(_tactical_signature(before))[:360],
            "after_signature": repr(_tactical_signature(after))[:360],
        })

        before_sig, after_sig = _tactical_signature(before), _tactical_signature(after)
        before_decision_sig = _decision_state_signature(before)
        after_decision_sig = _decision_state_signature(after)
        unchanged = (
            before_decision_sig is not None
            and after_decision_sig is not None
            and before_decision_sig == after_decision_sig
        )
        if unchanged and action in {"BUY", "SELL", "BUY_XP", "REROLL", "MOVE"}:
            if no_change_streak and no_change_streak[-1]["action"] != action:
                no_change_streak.clear()
            no_change_streak.append(evidence)
            if len(no_change_streak) == 2:
                emit(_alert(
                    "REPEATED_NO_STATE_CHANGE", "MEDIUM", "observation",
                    list(no_change_streak), f"2 ações {action} consecutivas sem mudança observável.",
                    confidence="high",
                    realized_cost=sum(
                        max(0.0, -x["progress"]["gold_delta"])
                        for x in no_change_streak if x["progress"].get("gold_delta") is not None
                    ),
                ))
        else:
            no_change_streak.clear()

        # Seed the initial pre-action state so A -> B -> A is recognized.
        before_visits = state_visits.setdefault(before_sig, deque(maxlen=window)) if before_sig is not None else deque()
        if before_sig is not None and not before_visits:
            baseline = dict(evidence)
            baseline["action"] = "STATE_BEFORE"
            baseline["step"] = int(entry["step"]) - 1 if isinstance(entry.get("step"), int) else entry.get("step")
            before_visits.append(baseline)

        signature = after_sig
        visits = state_visits.setdefault(signature, deque(maxlen=window)) if signature is not None else deque()
        if signature is not None and visits and after_sig != before_sig:
            previous = visits[-1]
            try:
                distance = int(entry.get("step")) - int(previous["step"])
            except (TypeError, ValueError):
                distance = 0
            if 1 <= distance <= window and previous.get("action") != action:
                cycle_evidence = [previous, evidence]
                emit(_alert(
                    "RECURRING_TACTICAL_STATE", "MEDIUM", "hypothesis", cycle_evidence,
                    "O mesmo estado tático reapareceu após outra ação; pode ser ciclo improdutivo ou retorno legítimo.",
                    confidence="medium",
                ))
        if signature is not None:
            visits.append(evidence)

        recent_actions.append(evidence)
        if len(recent_actions) == 4:
            action_tail = [item["action"] for item in recent_actions]
            if action_tail in (["BUY_XP", "REROLL", "BUY_XP", "REROLL"],
                               ["REROLL", "BUY_XP", "REROLL", "BUY_XP"]):
                emit(_alert(
                    "XP_REROLL_ALTERNATION", "MEDIUM", "hypothesis", list(recent_actions),
                    "Alternância XP/reroll repetida; comparar HP, nível-alvo, loja, reserva de juros e Planner antes de concluir indecisão.",
                    confidence="medium",
                    realized_cost=sum(max(0.0, -(x["progress"].get("gold_delta") or 0.0)) for x in recent_actions),
                ))

        if action == "REROLL":
            reroll_streak.append(evidence)
            observable = all(_has_observable_board_metrics(x["progress"]) for x in reroll_streak)
            if (len(reroll_streak) >= 3 and not reroll_alert_emitted and observable
                    and not any(_has_measurable_gain(x["progress"]) for x in reroll_streak)):
                cost = sum(
                    max(0.0, -x["progress"]["gold_delta"])
                    for x in reroll_streak if x["progress"].get("gold_delta") is not None
                )
                emit(_alert(
                    "REROLL_WITHOUT_BOARD_PROGRESS", "MEDIUM", "hypothesis", list(reroll_streak),
                    f"{len(reroll_streak)} rerolls consecutivos sem ganho mensurável nos indicadores de tabuleiro disponíveis; isso não prova que a loja não trouxe valor.",
                    confidence="medium", realized_cost=cost,
                ))
                reroll_alert_emitted = True
            reroll_streak = reroll_streak[-max(3, window):]
        else:
            reroll_streak = []
            reroll_alert_emitted = False

        if action in {"BUY", "SELL"}:
            before_counts = Counter(_champion(u) for _, u in _units(before, "bench") + _units(before, "board"))
            after_counts = Counter(_champion(u) for _, u in _units(after, "bench") + _units(after, "board"))
            changed = (after_counts - before_counts) if action == "BUY" else (before_counts - after_counts)
            champion = next(iter(changed), None)
            if champion:
                history = buy_sell.setdefault(champion.casefold(), deque(maxlen=window))
                history.append({**evidence, "champion": champion})
                actions = [x["action"] for x in history]
                if len(actions) >= 3 and actions[-3:] == ["BUY", "SELL", "BUY"]:
                    emit(_alert(
                        "BUY_SELL_REBUY", "HIGH", "hypothesis", list(history)[-3:],
                        f"{champion}: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova.",
                        confidence="medium",
                    ))

        before_direction = str(before.get("comp_direction") or before.get("composition_direction") or "").strip()
        if previous_direction is None and before_direction:
            previous_direction = before_direction
        direction = str(after.get("comp_direction") or after.get("composition_direction") or "").strip()
        if direction and direction != previous_direction:
            if previous_direction is not None:
                comp_changes.append({**evidence, "from_direction": previous_direction, "to_direction": direction})
            previous_direction = direction
            if len(comp_changes) >= 3:
                tail = list(comp_changes)[-3:]
                gains = [x["progress"] for x in tail]
                if not any(_has_measurable_gain(x) for x in gains):
                    emit(_alert(
                        "COMPOSITION_PIVOT_WITHOUT_GAIN", "MEDIUM", "hypothesis", tail,
                        "Três mudanças de direção sem ganho mensurável nos snapshots associados; falta de ganho não prova pivot ruim.",
                        confidence="low",
                    ))
                    observed_context = []
                    for pivot_event in tail:
                        correlation = _dict(pivot_event.get("correlation"))
                        available = {
                            key: value for key, value in correlation.items()
                            if value not in (None, {}, [])
                        }
                        observed_context.append(repr(available) if available else None)
                    # Only assert lack of new evidence when comparable producer
                    # context is actually present in every pivot event.
                    if (all(value is not None for value in observed_context)
                            and len(set(observed_context)) == 1):
                        alert = _alert(
                            "COMPOSITION_PIVOT_WITHOUT_NEW_EVIDENCE", "MEDIUM",
                            "hypothesis", tail,
                            "Os pivots repetidos não apresentam mudança nos dados observáveis de Evaluator, Planner, Controller ou contexto; dados ausentes não são tratados como evidência estável.",
                            confidence="low",
                        )
                        alert["new_evidence_status"] = "same_observed_context"
                        emit(alert)

        # Track repeated movement of the same unit between board and bench.
        before_locations = _unit_locations(before)
        after_locations = _unit_locations(after)
        for unit_key in set(before_locations) & set(after_locations):
            old_location, old_confidence = before_locations[unit_key]
            new_location, new_confidence = after_locations[unit_key]
            if old_location == new_location:
                continue
            history = unit_location_history.setdefault(unit_key, deque(maxlen=max(4, window)))
            history.append({**evidence, "unit_identity": unit_key,
                            "from_location": old_location, "to_location": new_location,
                            "identity_confidence": "high" if old_confidence == new_confidence == "high" else "low"})
            tail = list(history)[-3:]
            oscillates = (len(tail) == 3 and
                          tail[0]["from_location"] == tail[1]["to_location"] == tail[2]["from_location"] and
                          tail[0]["to_location"] == tail[1]["from_location"] == tail[2]["to_location"])
            if oscillates:
                emit(_alert(
                    "UNIT_LOCATION_OSCILLATION", "MEDIUM", "hypothesis", tail,
                    "A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades.",
                    confidence="medium" if tail[-1]["identity_confidence"] == "high" else "low",
                ))

        # Persistence requires an explicit negative viability signal from a producer.
        viable, plan = _planner_viability(payload, after)
        if viable is False:
            if low_viability_streak and low_viability_streak[-1].get("plan") != plan:
                low_viability_streak.clear()
            low_viability_streak.append({**evidence, "plan": plan, "viability": False})
            if len(low_viability_streak) >= 3:
                tail = list(low_viability_streak)[-3:]
                emit(_alert(
                    "LOW_VIABILITY_PLAN_PERSISTENCE", "HIGH", "hypothesis", tail,
                    "O produtor marcou explicitamente o plano como inviável em decisões consecutivas; verificar se surgiu evidência nova antes de concluir insistência contraproducente.",
                    confidence="medium",
                ))
        else:
            low_viability_streak.clear()

        recent.append(evidence)

    metrics = {
        "schema_version": SCHEMA_VERSION,
        "catalog_version": PATTERN_CATALOG_VERSION,
        "pattern_catalog": dict(sorted(CATALOG.items())),
        "actions": sum(action_counts.values()),
        "action_counts": dict(sorted(action_counts.items())),
        "round_counts": dict(sorted(round_counts.items())),
        "round_action_counts": {round_id: dict(sorted(counts.items())) for round_id, counts in sorted(round_action_counts.items())},
        "alert_counts": dict(sorted(counts.items())),
        "alerts": alerts,
        "quality": {
            "entries_with_before_after": processed,
            "window_size": window,
            "missing_before_after": missing_snapshots,
            "limitations": [
                "cycles are hypotheses unless a no-op or impossible transition is directly observed",
                "Evaluator and Planner are contextual evidence, not ground truth",
                "missing reward channels, masks, or state metrics remain unavailable",
                "no policy or reward is changed by this retrospective audit",
                "low-viability persistence requires an explicit producer boolean; absent viability is inconclusive",
                "unit-location oscillation uses UUID identity when available and lower-confidence fallback identity otherwise",
            ],
        },
    }
    report.setdefault("behavior_loop_audit", {})[player] = metrics
    return metrics
