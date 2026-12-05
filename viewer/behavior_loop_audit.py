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


def _board_signature(state: dict) -> tuple:
    values = []
    for location in ("board", "bench"):
        for slot, unit in _units(state, location):
            values.append((location, slot, _unit_key(unit, location, slot),
                           _champion(unit).casefold(), int(unit.get("star", 1) or 1)))
    return tuple(values)


def _shop_signature(state: dict) -> tuple | None:
    shop = state.get("shop")
    if not isinstance(shop, list):
        return None
    return tuple(
        (_champion(unit).casefold(), int(unit.get("star", 1) or 1), _number(unit.get("cost")))
        if isinstance(unit, dict) and unit.get("occupied", True) else None
        for unit in shop
    )


def _tactical_signature(state: dict) -> tuple:
    return (
        _board_signature(state),
        str(state.get("comp_direction") or state.get("composition_direction") or "").casefold(),
        str(state.get("comp_focus") or state.get("composition_focus") or "").casefold(),
        _number(state.get("level")),
    )


def _decision_state_signature(state: dict) -> tuple:
    return (
        _tactical_signature(state), _number(state.get("gold")),
        _number(state.get("xp")), _shop_signature(state),
    )


def _board_power(state: dict) -> float | None:
    for key in ("board_strength", "board_power", "team_strength"):
        value = _number(state.get(key))
        if value is not None:
            return value
    total = 0.0
    found = False
    for _, unit in _units(state, "board"):
        value = _number(unit.get("impact"))
        if value is not None:
            total += value
            found = True
    return total if found else None


def _progress(before: dict, after: dict) -> dict:
    before_power, after_power = _board_power(before), _board_power(after)
    before_units = _units(before, "board")
    after_units = _units(after, "board")
    before_stars = sum(int(u.get("star", 1) or 1) for _, u in before_units)
    after_stars = sum(int(u.get("star", 1) or 1) for _, u in after_units)
    before_traits, after_traits = before.get("active_traits"), after.get("active_traits")
    trait_delta = None
    if isinstance(before_traits, dict) and isinstance(after_traits, dict):
        trait_delta = sum(int(v or 0) for v in after_traits.values()) - sum(
            int(v or 0) for v in before_traits.values()
        )
    return {
        "board_power_delta": after_power - before_power if before_power is not None and after_power is not None else None,
        "board_unit_delta": len(after_units) - len(before_units),
        "board_star_sum_delta": after_stars - before_stars,
        "level_delta": (
            _number(after.get("level")) - _number(before.get("level"))
            if _number(after.get("level")) is not None and _number(before.get("level")) is not None else None
        ),
        "gold_delta": (
            _number(after.get("gold")) - _number(before.get("gold"))
            if _number(after.get("gold")) is not None and _number(before.get("gold")) is not None else None
        ),
        "synergy_count_delta": trait_delta,
    }


def _has_measurable_gain(progress: dict) -> bool:
    return any(
        isinstance(progress.get(key), (int, float)) and progress[key] > 0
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
    return {
        "code": code, "catalog_version": PATTERN_CATALOG_VERSION,
        "severity": severity, "classification": classification,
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
            continue
        processed += 1
        action = _action_name(entry)
        if action not in {"BUY", "SELL", "BUY_XP", "REROLL", "MOVE", "HOLD"}:
            continue
        action_counts[action] += 1
        rnd = str(entry.get("round") or "?")
        round_counts[rnd] += 1
        progress = _progress(before, after)
        evidence = _record_ref(entry, player, action)
        evidence.update({
            "progress": progress,
            "correlation": _correlation(entry),
            "before_signature": repr(_tactical_signature(before))[:360],
            "after_signature": repr(_tactical_signature(after))[:360],
        })

        before_sig, after_sig = _tactical_signature(before), _tactical_signature(after)
        unchanged = _decision_state_signature(before) == _decision_state_signature(after)
        if unchanged and action in {"BUY", "SELL", "BUY_XP", "REROLL", "MOVE"}:
            no_change_streak.append(evidence)
            if len(no_change_streak) >= 2 and all(x["action"] == action for x in no_change_streak):
                emit(_alert(
                    "REPEATED_NO_STATE_CHANGE", "MEDIUM", "observation",
                    list(no_change_streak), f"{len(no_change_streak)} ações {action} consecutivas sem mudança observável.",
                    confidence="high",
                    realized_cost=sum(max(0.0, -(x["progress"].get("gold_delta") or 0.0)) for x in no_change_streak),
                ))
        else:
            no_change_streak.clear()

        signature = after_sig
        visits = state_visits.setdefault(signature, deque(maxlen=window))
        if visits:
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
            if len(reroll_streak) >= 3:
                tail = reroll_streak[-3:]
                if not any(_has_measurable_gain(x["progress"]) for x in tail):
                    cost = sum(max(0.0, -(x["progress"].get("gold_delta") or 0.0)) for x in tail)
                    emit(_alert(
                        "REROLL_WITHOUT_BOARD_PROGRESS", "MEDIUM", "hypothesis", tail,
                        "Três rerolls na janela sem ganho observável de força, unidades, estrelas, nível ou sinergia; pode haver valor de loja não persistido.",
                        confidence="medium", realized_cost=cost,
                    ))
            reroll_streak = reroll_streak[-max(3, window):]
        else:
            reroll_streak = []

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

        recent.append(evidence)

    metrics = {
        "schema_version": SCHEMA_VERSION,
        "catalog_version": PATTERN_CATALOG_VERSION,
        "actions": sum(action_counts.values()),
        "action_counts": dict(sorted(action_counts.items())),
        "round_counts": dict(sorted(round_counts.items())),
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
            ],
        },
    }
    report.setdefault("behavior_loop_audit", {})[player] = metrics
    return metrics
