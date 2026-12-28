#!/usr/bin/env python3
"""Auditoria offline dos logs de uma partida TFT gerados pelo Viewer.

Aceita logs .tft e sidecars JSON locais da sessão.
Usa JSON estruturado e .tft como evidência complementar, sem alterar os logs originais.

Exemplos:
  python audit_viewer_match.py viewer/sessions/match-20261102-100200-75e2f079
  python audit_viewer_match.py caminho/player_1_log.tft --out-dir auditoria
  python audit_viewer_match.py viewer/sessions/match-... --strict
"""
from __future__ import annotations

import argparse
import faulthandler
import hashlib
import json
import os
import re
import sqlite3
import sys
import tempfile
import time
import traceback
from collections import Counter, defaultdict, deque
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

try:
    from scripts.strategic_economic_comparison import build_shadow_markdown_reports
except ImportError:  # Executed directly as scripts/audit_viewer_match.py
    from strategic_economic_comparison import build_shadow_markdown_reports

ACTION_NAMES = {0: "BUY", 1: "REROLL", 2: "BUY_XP", 3: "MOVE_BENCH",
                4: "MOVE_BOARD", 5: "SELL", 6: "PASS"}
MOVE_RE = re.compile(
    r"MOVE\s+(Bench\s*->\s*Board|Board\s*->\s*Board):\s*(.*?)\s*<->\s*(.*?)\s*\|\s*Rew:\s*([+-]?\d+(?:\.\d+)?)",
    re.IGNORECASE,
)
ROUND_RE = re.compile(r"FIM DO ROUND\s+(\d+)-(\d+)\s*\|\s*GOLD:\s*(\d+)", re.I)
STRATEGY_RE = re.compile(r"STRATEGY:\s*([^|]+)\|\s*COMP DIRECTION:\s*([^|]+)\|\s*FOCUS:\s*(.+)", re.I)


def add_issue(report: dict, severity: str, code: str, player: str, rnd: str,
              step: Any, message: str, evidence: Any = None) -> None:
    report["issues"].append({
        "severity": severity, "code": code, "player": player, "round": rnd or "?",
        "step": step, "message": message, "evidence": evidence,
    })


def deduplicate_issues_disk_backed(issues, progress_callback=None):
    """Deduplicate findings on disk while preserving first-seen order and exact counts."""
    try:
        from viewer.partitioned_artifacts import (
            DiskBackedJsonEntries, connect_temporary_sqlite,
        )
    except ImportError:
        from partitioned_artifacts import (
            DiskBackedJsonEntries, connect_temporary_sqlite,
        )
    unique = DiskBackedJsonEntries()
    connection = connect_temporary_sqlite()
    connection.execute(
        "CREATE TABLE issue_identity (identity_key TEXT PRIMARY KEY) WITHOUT ROWID"
    )
    summary: Counter[str] = Counter()
    processed = 0
    try:
        for item in issues:
            processed += 1
            key = (
                item["severity"], item["code"], item["player"],
                item["round"], item["step"], item["message"],
            )
            encoded_key = json.dumps(
                key, ensure_ascii=False, separators=(",", ":"), default=str
            )
            inserted = connection.execute(
                "INSERT OR IGNORE INTO issue_identity(identity_key) VALUES (?)",
                (encoded_key,),
            ).rowcount
            if inserted:
                unique.append(item)
                summary[item["severity"]] += 1
            if callable(progress_callback) and (
                processed % 256 == 0
            ):
                progress_callback(processed)
        connection.commit()
    except BaseException:
        unique.close()
        raise
    finally:
        connection.close()
    if callable(progress_callback):
        progress_callback(processed)
    return unique, dict(summary), processed


def get_round(entry: dict) -> str:
    if entry.get("stage") is not None and entry.get("round_in_stage") is not None:
        return f"{entry['stage']}-{entry['round_in_stage']}"
    return str(entry.get("round", "?"))


def get_state(entry: dict, field: str) -> dict:
    payload = entry.get("payload") or {}
    state = payload.get(field)
    if isinstance(state, dict):
        return state
    if field == "state_after" and isinstance(payload.get("state"), dict):
        return payload["state"]
    return {}


def unit_name(unit: Any) -> str:
    if not isinstance(unit, dict):
        return ""
    return str(unit.get("champion_id") or unit.get("apiName") or unit.get("name") or "").strip()


def is_occupied(unit: Any) -> bool:
    return isinstance(unit, dict) and unit.get("occupied", True) and bool(unit_name(unit))


def iter_units(state: dict, locations=("board", "bench")):
    """Yield occupied units from flat or nested arrays, preserving board coordinates."""
    for location in locations:
        units = state.get(location) or []
        if not isinstance(units, list):
            continue
        flat_index = 0
        for index, item in enumerate(units):
            if isinstance(item, list):
                for col, unit in enumerate(item):
                    if is_occupied(unit):
                        if isinstance(unit, dict):
                            unit.setdefault("_audit_row", index)
                            unit.setdefault("_audit_col", col)
                        yield location, flat_index, unit
                    flat_index += 1
            else:
                if is_occupied(item):
                    if isinstance(item, dict) and location == "board" and len(units) >= 28:
                        item.setdefault("_audit_row", index // 7)
                        item.setdefault("_audit_col", index % 7)
                    yield location, index, item
                flat_index += 1


def signature(state: dict) -> tuple:
    result = []
    for location, slot, unit in iter_units(state):
        result.append((location, slot,
                       str(unit.get("uuid") or unit_name(unit)),
                       int(unit.get("star", 1) or 1)))
    return tuple(sorted(result))


def positions(state: dict) -> dict:
    result = {}
    for location, slot, unit in iter_units(state):
        ident = str(unit.get("uuid") or unit_name(unit))
        result[ident] = (location, slot, int(unit.get("star", 1) or 1))
    return result


def _ordered_entries(entries):
    """Use disk-backed ordering when available; retain legacy list semantics."""
    iterator = getattr(entries, "iter_sorted", None)
    if callable(iterator):
        return iterator()
    return sorted(entries, key=lambda e: (e.get("sequence_id", 0), e.get("step", 0)))


def read_json(path: Path):
    manifest_path = path.with_name(path.name + ".manifest.json")
    partitioned = manifest_path.is_file()
    if not partitioned and path.is_file() and path.stat().st_size < 4096:
        try:
            pointer = json.loads(path.read_text(encoding="utf-8-sig"))
            partitioned = pointer.get("log_format") == "tft_player_log_partitioned"
        except (OSError, json.JSONDecodeError):
            pass
    try:
        from viewer.partitioned_artifacts import (
            find_orphaned_json_document_parts, read_partitioned_json_document,
        )
        data = read_partitioned_json_document(path)
        orphaned_parts = find_orphaned_json_document_parts(path)
        if orphaned_parts:
            print(
                f"[WARN] {path.name}: partes JSON órfãs de gravação interrompida: {orphaned_parts}",
                file=sys.stderr,
            )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        if partitioned:
            raise ValueError(f"Log JSON particionado íntegro não pôde ser validado: {path}: {exc}") from exc
        print(f"[WARN] Falha lendo {path}: {exc}", file=sys.stderr)
        return None
    if not isinstance(data, dict) or not hasattr(data.get("entries"), "__iter__") or not hasattr(data.get("entries"), "__len__"):
        print(f"[WARN] Formato não reconhecido em {path}", file=sys.stderr)
        return None
    return data


def _occupied_units(state: dict, location: str) -> list[dict]:
    return [u for _, _, u in iter_units(state, (location,))]


def _board_power(state: dict) -> float:
    return sum(float(u.get("impact", 0.0) or 0.0)
               for u in _occupied_units(state, "board"))


def _star_counts(state: dict) -> Counter:
    return Counter(int(u.get("star", 1) or 1)
                   for u in _occupied_units(state, "board") + _occupied_units(state, "bench"))


def _pair_count(state: dict) -> int:
    counts = Counter(unit_name(u).casefold()
                     for u in _occupied_units(state, "board") + _occupied_units(state, "bench")
                     if int(u.get("star", 1) or 1) == 1)
    return sum(1 for count in counts.values() if count >= 2)




def _normalized_unit_id(value: Any) -> str:
    raw = unit_name(value) if isinstance(value, dict) else str(value or "")
    normalized = re.sub(r"[^a-z0-9]+", "", raw.casefold())
    return re.sub(r"^tft[0-9]*", "", normalized)


def _owned_copy_count(state: dict, champion: str) -> int:
    key = _normalized_unit_id(champion)
    copies = 0
    for _, _, unit in iter_units(state):
        if _normalized_unit_id(unit) != key:
            continue
        star = max(1, min(3, int(unit.get("star", 1) or 1)))
        copies += 1 if star == 1 else (3 if star == 2 else 9)
    return copies


def _same_star_copy_count(state: dict, champion: str, star: int) -> int:
    key = _normalized_unit_id(champion)
    return sum(1 for _, _, unit in iter_units(state)
               if _normalized_unit_id(unit) == key
               and int(unit.get("star", 1) or 1) == star)


def _newly_acquired_uuid(before: dict, after: dict, champion: str) -> str | None:
    before_ids = {str(u.get("uuid")) for _, _, u in iter_units(before) if u.get("uuid")}
    key = _normalized_unit_id(champion)
    added = [u for _, _, u in iter_units(after)
             if _normalized_unit_id(u) == key and u.get("uuid")
             and str(u.get("uuid")) not in before_ids]
    return str(added[0]["uuid"]) if len(added) == 1 else None


def _plan_signature(state: dict) -> tuple:
    return (_normalized_unit_id(state.get("comp_direction")),
            _normalized_unit_id(state.get("comp_focus")),
            tuple(sorted(_normalized_unit_id(x) for x in (state.get("core_units") or []))))

def _sale_funds_next_action(actions, sale_index: int, sale_round: str,
                            gold_before_sale: int, gold_after_sale: int) -> bool:
    """Return true only when sale proceeds make the next real spend affordable."""
    for later_entry in actions[sale_index + 1:sale_index + 3]:
        if get_round(later_entry) != sale_round:
            break
        later_payload = later_entry.get("payload") or {}
        later_action = later_payload.get("action") or []
        name = str(later_payload.get("action_name") or
                   ACTION_NAMES.get(later_action[0], "UNKNOWN"))
        cost = 0
        if name == "BUY_XP":
            cost = 4
        elif name == "REROLL":
            cost = 2
        elif name == "BUY" and len(later_action) > 1:
            shop = (later_payload.get("state_before") or {}).get("shop") or []
            slot = int(later_action[1])
            offer = shop[slot] if 0 <= slot < len(shop) else None
            if isinstance(offer, dict) and offer.get("occupied", True):
                cost = max(0, int(offer.get("cost", 0) or 0))
        if cost > 0 and gold_before_sale < cost <= gold_after_sale:
            return True
    return False


def audit_purchase_sequences(entries: list[dict], player: str, report: dict) -> None:
    """Correlate buys/sells and count comp-core sales only after the comp decision."""
    try:
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
    except ImportError:
        from partitioned_artifacts import DiskBackedJsonEntries
    actions = DiskBackedJsonEntries()
    for entry in _ordered_entries(entries):
        if not isinstance(entry, dict) or entry.get("event_type") not in ("action", "round_finished"):
            continue
        payload = entry.get("payload") or {}
        if payload.get("action"):
            actions.append(entry)

    def direction_of(state: dict, payload: dict | None = None) -> str:
        payload = payload or {}
        diagnostics = payload.get("composition_diagnostics") or {}
        strategy = (state.get("strategy") or payload.get("strategy_after")
                    or payload.get("strategy") or {})
        if not isinstance(strategy, dict):
            strategy = {}
        value = (state.get("comp_direction") or state.get("composition_direction")
                 or strategy.get("composition_direction")
                 or diagnostics.get("composition_direction") or "")
        value = str(value).strip()
        return "" if value in ("", "—", "-", "None", "null") else value

    # The first observed non-empty direction is the decision boundary. Earlier
    # sales are part of scouting and must not be judged against a comp that did
    # not exist yet. This also works with older logs that lack an explicit
    # composition_decision_round field.
    decision_start_index = None
    decision_round = None
    for idx, entry in enumerate(actions):
        payload = entry.get("payload") or {}
        state_after = payload.get("state_after") or {}
        strategy_after = payload.get("strategy_after") or {}
        explicit_round = (state_after.get("composition_decision_round")
                          or payload.get("composition_decision_round")
                          or (strategy_after.get("composition_decision_round")
                              if isinstance(strategy_after, dict) else None))
        if explicit_round is not None or direction_of(state_after, payload):
            decision_start_index = idx
            decision_round = explicit_round or get_round(entry)
            break

    metrics = {
        "buys": 0, "sells": 0, "reversed_1": 0, "reversed_2": 0, "reversed_4": 0,
        "net_gold_lost_reversed": 0, "upgrade_completing_buys": 0,
        "pair_building_buys": 0,
        "buys_with_positive_comp_fit": 0, "buys_with_board_gain": 0, "buys_with_synergy_milestone": 0,
        "core_or_pair_sales": 0, "core_unit_sales": 0,
        "core_pair_sales_before_comp_decision_ignored": 0,
        "confirmed_pair_path_losses": 0, "ambiguous_identity_sales": 0,
        "composition_decision_found": decision_start_index is not None,
        "composition_decision_round": decision_round,
        "composition_decision_action_index": decision_start_index,
        "classified_sales": {},
        "purchase_records": DiskBackedJsonEntries(),
        "sale_review_records": DiskBackedJsonEntries(),
        "sale_potential_records": DiskBackedJsonEntries(),
        "upgrade_potential_sales": 0,
        "high_upgrade_potential_sales": 0,
    }
    purchases = []
    classifications = Counter()
    sale_review_records = metrics["sale_review_records"]
    for idx, entry in enumerate(actions):
        payload = entry.get("payload") or {}
        action = payload.get("action") or []
        before, after = payload.get("state_before") or {}, payload.get("state_after") or {}
        name = str(payload.get("action_name") or ACTION_NAMES.get(action[0], "UNKNOWN"))
        rnd, step = get_round(entry), entry.get("step")
        if name == "BUY" and len(action) > 1:
            shop = before.get("shop") or []
            slot = int(action[1])
            unit = shop[slot] if 0 <= slot < len(shop) else None
            if not isinstance(unit, dict) or not unit.get("occupied", True):
                continue
            champion = unit_name(unit)
            fit = ((payload.get("composition_diagnostics") or {}).get("unit_fit") or {})
            fit_score = float(fit.get("focus_fit_score", 0.0) or 0.0) + (5.0 if fit.get("core_unit_match") else 0.0)
            economic = payload.get("economic_diagnostics") or {}
            synergy_gain = len(economic.get("synergy_milestones_changed") or {})
            stars_before, stars_after = _star_counts(before), _star_counts(after)
            upgrade_completed = (
                stars_after[2] > stars_before[2] or stars_after[3] > stars_before[3]
            )
            purchased_star = max(1, min(3, int(unit.get("star", 1) or 1)))
            pair_threshold = 2 if purchased_star == 1 else 3 if purchased_star == 2 else 99
            pair_built = (
                purchased_star in (1, 2)
                and _same_star_copy_count(before, champion, purchased_star) < pair_threshold
                and _same_star_copy_count(after, champion, purchased_star) >= pair_threshold
            )
            board_gain = _board_power(after) > _board_power(before) + 1e-6
            metrics["buys"] += 1
            metrics["upgrade_completing_buys"] += int(upgrade_completed)
            metrics["pair_building_buys"] += int(pair_built)
            metrics["buys_with_positive_comp_fit"] += int(fit_score > 0)
            metrics["buys_with_board_gain"] += int(board_gain)
            metrics["buys_with_synergy_milestone"] += int(synergy_gain > 0)
            strategic_value = fit_score + (2.0 if upgrade_completed else 0.0) + 1.5 * synergy_gain + max(
                0, _pair_count(after) - _pair_count(before))
            if board_gain:
                strategic_value += 1.0
            record = {
                "champion": champion, "uuid": _newly_acquired_uuid(before, after, champion), "buy_action_index": idx,
                "step": step, "round": rnd,
                "cost": max(0, int(unit.get("cost", 0) or 0)), "fit_score": fit_score,
                "strategic_value": round(strategic_value, 4),
                "upgrade_completed": upgrade_completed, "pair_built": pair_built,
                "purchased_star": purchased_star,
                "pair_count_before": _pair_count(before),
                "pair_count_after": _pair_count(after), "board_power_before": _board_power(before),
                "board_power_after": _board_power(after), "gold_before": before.get("gold"),
                "gold_after": after.get("gold"), "comp_direction": direction_of(after, payload), "plan_signature": _plan_signature(after),
                "sold": False, "classification": "NOT_REVERSED",
            }
            purchases.append(record)
            metrics["purchase_records"].append(record)
        elif name == "SELL" and len(action) > 2:
            bench = before.get("bench") or []
            slot = int(action[2])
            unit = bench[slot] if 0 <= slot < len(bench) else None
            if not isinstance(unit, dict) or not unit.get("occupied", True):
                continue
            champion = unit_name(unit)
            metrics["sells"] += 1
            after_comp_decision = (
                decision_start_index is not None and idx >= decision_start_index
            )
            core_units = (before.get("core_units") or after.get("core_units") or [])
            champion_key = _normalized_unit_id(champion)
            core_keys = {_normalized_unit_id(value) for value in core_units if _normalized_unit_id(value)}
            copies_before = _owned_copy_count(before, champion)
            copies_after = _owned_copy_count(after, champion)
            # Selling a duplicate of a core champion is not a core loss while
            # another copy remains on the board or bench.
            core_sale = (after_comp_decision and champion_key in core_keys
                         and copies_before > 0 and copies_after == 0)

            # Pair potential is champion- and star-tier-specific. A global pair
            # count can stay unchanged when a different champion forms a pair;
            # conversely, a same-star pair may disappear because copies merged
            # into a higher-star unit. Do not report that merge as a lost pair.
            sold_star = max(1, min(3, int(unit.get("star", 1) or 1)))
            same_star_before = _same_star_copy_count(before, champion, sold_star)
            same_star_after = _same_star_copy_count(after, champion, sold_star)
            one_star_before = _same_star_copy_count(before, champion, 1)
            remaining_same_star = max(0, same_star_before - 1)
            if sold_star == 1 and remaining_same_star > 0:
                upgrade_path_strength = 1.0 / remaining_same_star
            elif sold_star == 2 and remaining_same_star > 0:
                upgrade_path_strength = min(1.0, 0.65 + 0.15 * (remaining_same_star - 1))
            elif sold_star == 2 and one_star_before >= 3:
                upgrade_path_strength = 0.45
            else:
                upgrade_path_strength = 0.0
            metrics["upgrade_potential_sales"] += int(upgrade_path_strength > 0.0)
            metrics["high_upgrade_potential_sales"] += int(upgrade_path_strength >= 0.65)
            metrics["sale_potential_records"].append({
                "step": step, "round": rnd, "champion": champion,
                "sold_star": sold_star, "copies_before": copies_before,
                "copies_after": copies_after, "same_star_before": same_star_before,
                "same_star_after": same_star_after, "one_star_before": one_star_before,
                "upgrade_path_strength": round(upgrade_path_strength, 4),
                "core_unit": champion_key in core_keys,
                "composition_decided": after_comp_decision,
                "bench_was_full": len([u for u in bench if isinstance(u, dict) and u.get("occupied", True)]) >= 9,
            })
            higher_star_before = sum(
                _same_star_copy_count(before, champion, star)
                for star in range(sold_star + 1, 4)
            )
            higher_star_after = sum(
                _same_star_copy_count(after, champion, star)
                for star in range(sold_star + 1, 4)
            )
            pair_lost = (
                after_comp_decision and sold_star in (1, 2)
                and same_star_before >= 2 and same_star_after < 2
                and higher_star_after <= higher_star_before
            )

            # Do not penalize a core/pair sale if its replacement benefit appears
            # in the same decision or in the next few actions of the same round.
            core_sale_candidate, pair_lost_candidate = core_sale, pair_lost
            try:
                synergy_gain = (before.get("synergy_score") is not None
                                and after.get("synergy_score") is not None
                                and float(after["synergy_score"]) > float(before["synergy_score"]) + 1e-6)
            except (TypeError, ValueError):
                synergy_gain = False
            try:
                positioning_gain = (before.get("positioning_score") is not None
                                    and after.get("positioning_score") is not None
                                    and float(after["positioning_score"]) > float(before["positioning_score"]) + 0.25)
            except (TypeError, ValueError):
                positioning_gain = False
            immediate_board_gain = _board_power(after) > _board_power(before) + 0.5
            future_compensation = []
            for later_entry in actions[idx + 1:idx + 4]:
                if get_round(later_entry) != rnd:
                    break
                later_payload = later_entry.get("payload") or {}
                later_state = later_payload.get("state_after") or {}
                if not later_state:
                    continue
                board_delta = _board_power(later_state) - _board_power(after)
                upgrade_delta = _star_counts(later_state)[2] - _star_counts(after)[2]
                try:
                    later_synergy_gain = (
                        later_state.get("synergy_score") is not None
                        and after.get("synergy_score") is not None
                        and float(later_state["synergy_score"]) > float(after["synergy_score"]) + 1e-6
                    )
                except (TypeError, ValueError):
                    later_synergy_gain = False
                if board_delta > 0.5 or upgrade_delta > 0 or later_synergy_gain:
                    future_compensation.append({
                        "step": later_entry.get("step"), "board_power_delta": round(board_delta, 4),
                        "upgrade_delta": upgrade_delta, "synergy_gain": later_synergy_gain,
                    })
            compensated_sale = (
                synergy_gain or positioning_gain or immediate_board_gain or bool(future_compensation)
            )
            core_sale = core_sale_candidate and not compensated_sale
            pair_lost = pair_lost_candidate and not compensated_sale
            if core_sale_candidate or pair_lost_candidate:
                sale_review_records.append({
                    "step": step, "round": rnd, "champion": champion,
                    "core_sale_candidate": core_sale_candidate,
                    "pair_loss_candidate": pair_lost_candidate,
                    "compensated": compensated_sale,
                    "compensation": {
                        "immediate_synergy_gain": synergy_gain,
                        "immediate_positioning_gain": positioning_gain,
                        "immediate_board_gain": immediate_board_gain,
                        "future": future_compensation,
                    },
                    "copies_before": copies_before, "copies_after": copies_after,
                    "same_star_before": same_star_before, "same_star_after": same_star_after,
                    "one_star_before": one_star_before,
                    "upgrade_path_strength": round(upgrade_path_strength, 4),
                    "board_power_before": _board_power(before), "board_power_after": _board_power(after),
                })
            if not after_comp_decision and (
                (sold_star in (1, 2) and same_star_before >= 2 and same_star_after < 2)
                or champion_key in core_keys
            ):
                metrics["core_pair_sales_before_comp_decision_ignored"] += 1
            if pair_lost:
                metrics["confirmed_pair_path_losses"] += 1
            if core_sale:
                metrics["core_unit_sales"] += 1
            if core_sale or pair_lost:
                metrics["core_or_pair_sales"] += 1
                code = "SOLD_CORE_UNIT" if core_sale else "SOLD_UPGRADE_PAIR_COPY"
                severity = "HIGH" if core_sale else "MEDIUM"
                reason = ("removeu a última cópia de uma unidade core"
                          if core_sale else "removeu uma das cópias que formavam um par do mesmo campeão/estrela")
                add_issue(report, severity, code, player, rnd, step,
                          f"Venda de '{champion}' {reason} após a decisão da composição; conferir substituição e evolução de estrelas.",
                          {"champion": champion, "core_sale": core_sale, "pair_lost": pair_lost,
                           "composition_decision_round": decision_round,
                           "same_star_copies_before": same_star_before,
                           "same_star_copies_after": same_star_after,
                           "higher_star_copies_before": higher_star_before,
                           "higher_star_copies_after": higher_star_after,
                           "owned_copies_before": copies_before, "owned_copies_after": copies_after,
                           "global_pair_count_before": _pair_count(before),
                           "global_pair_count_after": _pair_count(after),
                           "gold_before": before.get("gold"), "gold_after": after.get("gold")})
            sold_uuid = unit.get("uuid")
            pending = [p for p in purchases if not p["sold"]
                       and 1 <= idx - p["buy_action_index"] <= 4
                       and _normalized_unit_id(p["champion"]) == champion_key]
            if sold_uuid:
                pending = [p for p in pending if p.get("uuid") == sold_uuid]
            else:
                pending = [p for p in pending if not p.get("uuid")]
            match = pending[0] if len(pending) == 1 else None
            if match is None and any(
                not p["sold"] and 1 <= idx - p["buy_action_index"] <= 4
                and _normalized_unit_id(p["champion"]) == champion_key
                for p in purchases
            ):
                metrics["ambiguous_identity_sales"] += 1
                classifications["UNKNOWN"] += 1
                continue
            if match is None:
                classifications["UNKNOWN"] += 1
                continue
            distance = idx - match["buy_action_index"]
            bench_units = _occupied_units(before, "bench")
            bench_was_full = bool(before.get("bench")) and len(bench_units) >= len(before.get("bench") or [])
            comp_changed = (_plan_signature(before) != match.get("plan_signature", ("", "", ()))
                            and _plan_signature(before) != ("", "", ()))
            intervening = actions[match["buy_action_index"] + 1:idx]
            deployed = bool(match.get("uuid")) and any(
                any(str(u.get("uuid") or "") == match["uuid"]
                    for u in _occupied_units(((item.get("payload") or {}).get("state_after") or {}), "board"))
                for item in intervening)
            current_owned_uuids = {
                str(unit.get("uuid"))
                for location in ("board", "bench")
                for unit in _occupied_units(before, location)
                if unit.get("uuid")
            }
            better_alternative = any(
                candidate["buy_action_index"] > match["buy_action_index"]
                and candidate["buy_action_index"] < idx
                and candidate.get("uuid") in current_owned_uuids
                and (
                    float(candidate.get("fit_score", 0.0)) >= float(match.get("fit_score", 0.0)) + 0.10
                    or float(candidate.get("strategic_value", 0.0)) >= float(match.get("strategic_value", 0.0)) + 2.0
                )
                for candidate in purchases
            )
            sale_gold_delta = int(after.get("gold") or 0) - int(before.get("gold") or 0)
            economic_need = _sale_funds_next_action(
                actions, idx, rnd, int(before.get("gold") or 0), int(after.get("gold") or 0)
            )
            if bench_was_full:
                classification = "BENCH_CAPACITY"
            elif economic_need:
                classification = "ECONOMIC_NEED"
            elif comp_changed:
                classification = "COMP_TRANSITION"
            elif better_alternative:
                classification = "EXPERIMENTAL_REPLACED"
            elif match["upgrade_completed"] or match.get("pair_built"):
                classification = "PAIR_OR_UPGRADE"
            elif deployed:
                classification = "DEPLOYED_THEN_SOLD"
            elif (
                float(match.get("fit_score", 0.0)) <= 0.20
                and float(match.get("strategic_value", 0.0)) < 1.0
            ):
                classification = "IMPULSIVE_REVERSED"
            else:
                classification = "UNJUSTIFIED_REVIEW"
            match.update({"sold": True, "classification": classification, "sell_step": step,
                          "sell_round": rnd, "actions_to_sale": distance,
                          "sale_gold_delta": sale_gold_delta,
                          "better_alternative_found": better_alternative,
                          "economic_need": economic_need,
                          "bench_was_full": bench_was_full,
                          "composition_changed": comp_changed})
            match["net_gold_lost"] = max(0, match["cost"] - match["sale_gold_delta"])
            classifications[classification] += 1
            if classification == "IMPULSIVE_REVERSED":
                metrics["net_gold_lost_reversed"] += match["net_gold_lost"]
                metrics["reversed_1"] += int(distance <= 1)
                metrics["reversed_2"] += int(distance <= 2)
                metrics["reversed_4"] += int(distance <= 4)
                add_issue(report, "MEDIUM", "PURCHASE_REVERSED", player, rnd, step,
                          f"Compra de baixo valor estratégico ({champion}) vendida após {distance} ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.",
                          {"buy_step": match["step"], "cost": match["cost"],
                           "sale_gold_delta": match["sale_gold_delta"],
                           "net_gold_lost": match["net_gold_lost"], "fit_score": match["fit_score"],
                           "strategic_value": match.get("strategic_value")})
            elif classification == "UNJUSTIFIED_REVIEW":
                add_issue(report, "LOW", "PURCHASE_SALE_REVIEW", player, rnd, step,
                          f"Compra de {champion} foi vendida sem justificativa confirmada; manter como revisão, não como compra impulsiva.",
                          {"buy_step": match["step"], "fit_score": match["fit_score"],
                           "strategic_value": match.get("strategic_value")})
    metrics["classified_sales"] = dict(classifications)
    metrics["sale_review_records"] = sale_review_records
    metrics["sales_requiring_review"] = sum(
        1 for item in sale_review_records if not item["compensated"]
    )
    metrics["sales_with_demonstrated_compensation"] = sum(
        1 for item in sale_review_records if item["compensated"]
    )
    strategic_value_sum = 0.0
    strategic_value_count = 0
    for record in metrics["purchase_records"]:
        strategic_value_sum += float(record.get("strategic_value", 0.0))
        strategic_value_count += 1
    metrics["average_strategic_value_per_purchase"] = (
        round(strategic_value_sum / strategic_value_count, 4)
        if strategic_value_count else 0.0
    )
    buys = max(1, metrics["buys"])
    metrics["upgrade_completion_rate"] = round(metrics["upgrade_completing_buys"] / buys, 4)
    metrics["positive_comp_fit_rate"] = round(metrics["buys_with_positive_comp_fit"] / buys, 4)
    metrics["board_gain_rate"] = round(metrics["buys_with_board_gain"] / buys, 4)
    metrics["synergy_milestone_rate"] = round(metrics["buys_with_synergy_milestone"] / buys, 4)
    actions.close()
    report.setdefault("purchase_sequence_metrics", {})[player] = metrics


def audit_economic_actions(entries: list[dict], player: str, report: dict) -> None:
    """Summarize action-level economic telemetry emitted by the native engine/viewer."""
    actions = [
        entry for entry in entries
        if isinstance(entry, dict) and entry.get("event_type") == "action"
        and isinstance((entry.get("payload") or {}).get("economic_diagnostics"), dict)
    ]
    totals = Counter()
    by_action = defaultdict(lambda: {
        "actions": 0, "gold_spent": 0, "gold_recovered": 0,
        "measurable_improvements": 0, "potential_interest_lost": 0,
    })
    by_stage = defaultdict(lambda: {"gold_spent": 0, "actions": 0})
    xp_without_level_up = 0
    xp_level_up_unused = 0
    rerolls_without_immediate_gain = 0
    rerolls_followed_by_pass = 0
    interest_threshold_crossings = 0
    reward_component_samples = 0
    final_gold = None
    final_board_power = None
    for index, entry in enumerate(actions):
        payload = entry.get("payload") or {}
        diag = payload.get("economic_diagnostics") or {}
        action_name = str(payload.get("action_name", "UNKNOWN"))
        stage = str(entry.get("stage", "?"))
        bucket = by_action[action_name]
        bucket["actions"] += 1
        cost = max(0, int(diag.get("action_cost", 0) or 0))
        recovered = max(0, int(diag.get("sale_proceeds", 0) or 0))
        bucket["gold_spent"] += cost
        bucket["gold_recovered"] += recovered
        bucket["measurable_improvements"] += int(bool(diag.get("measurable_improvement")))
        potential_delta = int(diag.get("potential_interest_delta", 0) or 0)
        if potential_delta < 0:
            bucket["potential_interest_lost"] += -potential_delta
        by_stage[stage]["gold_spent"] += cost
        by_stage[stage]["actions"] += 1
        totals["actions"] += 1
        totals["gold_spent"] += cost
        totals["gold_recovered"] += recovered
        totals["potential_interest_lost"] += max(0, -potential_delta)
        if potential_delta < 0:
            interest_threshold_crossings += 1
        if action_name == "BUY_XP" and diag.get("reason_code") == "XP_NO_LEVEL_UP":
            xp_without_level_up += 1
        if action_name == "BUY_XP" and diag.get("reason_code") == "XP_LEVEL_UP":
            after_level = int(diag.get("level_after", 0) or 0)
            state_after_xp = payload.get("state_after") or {}
            board_after_xp = sum(bool(unit.get("occupied")) for unit in state_after_xp.get("board", []) if isinstance(unit, dict))
            used_new_slot = False
            for later in actions[index + 1:]:
                if later.get("round") != entry.get("round") or later.get("stage") != entry.get("stage"):
                    break
                later_payload = later.get("payload") or {}
                if later_payload.get("action_name") == "PASS":
                    break
                if later_payload.get("action_name") == "MOVE_BENCH":
                    later_state = later_payload.get("state_after") or {}
                    later_board = sum(bool(unit.get("occupied")) for unit in later_state.get("board", []) if isinstance(unit, dict))
                    if later_board > board_after_xp and later_board <= after_level:
                        used_new_slot = True
                        break
            if not used_new_slot and board_after_xp < after_level:
                xp_level_up_unused += 1
        if action_name == "REROLL" and diag.get("reason_code") == "REROLL_NO_IMMEDIATE_BOARD_GAIN":
            rerolls_without_immediate_gain += 1
            if index + 1 < len(actions):
                next_entry = actions[index + 1]
                same_round = (
                    next_entry.get("round") == entry.get("round")
                    and next_entry.get("stage") == entry.get("stage")
                )
                if same_round and next_entry.get("payload", {}).get("action_name") == "PASS":
                    rerolls_followed_by_pass += 1
        if payload.get("action_reward") is not None:
            reward_component_samples += 1
        after = payload.get("state_after") or {}
        # Keep the death-causing decision, but never publish terminal eliminated
        # gold/board as a living player strategic final state.
        if after and after.get("alive") is not False and not after.get("eliminated"):
            final_gold = after.get("gold", final_gold)
            final_board_power = after.get("board_power", final_board_power)
    if not actions:
        return
    report.setdefault("economic_action_metrics", {})[player] = {
        **dict(totals),
        "by_action": {name: dict(values) for name, values in sorted(by_action.items())},
        "by_stage": {stage: dict(values) for stage, values in sorted(by_stage.items())},
        "xp_without_level_up": xp_without_level_up,
        "xp_level_up_unused": xp_level_up_unused,
        "rerolls_without_immediate_gain": rerolls_without_immediate_gain,
        "rerolls_followed_by_pass": rerolls_followed_by_pass,
        "interest_threshold_crossings": interest_threshold_crossings,
        "final_gold": final_gold,
        "final_board_power": final_board_power,
        "action_reward_samples": reward_component_samples,
        "interpretation": "No-immediate-gain is a diagnostic, not proof that an action was strategically wrong.",
    }


def audit_xp_stabilization_opportunities(entries: list[dict], player: str, report: dict) -> None:
    """Surface XP/stabilization decision windows without assuming an action was mandatory."""
    try:
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
    except ImportError:
        from partitioned_artifacts import DiskBackedJsonEntries
    ordered = (entry for entry in _ordered_entries(entries)
               if isinstance(entry, dict) and entry.get("event_type") == "action")
    xp_buys = DiskBackedJsonEntries()
    review_windows = DiskBackedJsonEntries()
    for index, entry in enumerate(ordered):
        payload = entry.get("payload") or {}
        before = payload.get("state_before") or {}
        after = payload.get("state_after") or {}
        econ = payload.get("economic_diagnostics") or {}
        context = payload.get("decision_context") or {}
        action = str(payload.get("action_name") or "UNKNOWN")
        strategy = str(context.get("strategy") or before.get("strategy_name") or "").upper()
        try:
            gold = int(before.get("gold", econ.get("gold_before", 0)) or 0)
            level = int(before.get("level", econ.get("level_before", 0)) or 0)
            hp = int(before.get("hp", context.get("hp", 0)) or 0)
            target_level = int(before.get("target_level") or before.get("level_target") or 8)
        except (TypeError, ValueError):
            continue
        target_level = max(1, min(10, target_level))
        if action == "BUY_XP":
            xp_buys.append({
                "round": get_round(entry), "step": entry.get("step"),
                "gold_before": gold, "gold_after": after.get("gold"),
                "level_before": level, "level_after": after.get("level"),
                "xp_before": before.get("xp"), "xp_after": after.get("xp"),
                "reason_code": econ.get("reason_code"),
                "strategy": strategy or "UNKNOWN", "hp_before": hp or None,
            })
        if action not in ("PASS", "REROLL") or gold < 4 or level >= target_level:
            continue
        is_slowroll = "SLOWROLL" in strategy
        stabilization_context = (
            hp > 0 and hp <= 40
        ) or any(token in strategy for token in ("STABILIZE", "FAST8", "FAST_8"))
        if is_slowroll or not stabilization_context:
            continue
        review_windows.append({
            "round": get_round(entry), "step": entry.get("step"), "action": action,
            "strategy": strategy or "UNKNOWN", "gold_before": gold, "hp_before": hp or None,
            "level_before": level, "target_level": target_level,
            "board_units": len(_occupied_units(before, "board")),
            "reason_code": econ.get("reason_code"),
            "interpretation": "janela para revisar XP/estabilização; não prova que comprar XP era melhor que comprar unidades ou preservar juros",
        })
    report.setdefault("xp_stabilization_metrics", {})[player] = {
        "xp_purchases": len(xp_buys), "xp_purchase_records": xp_buys,
        "review_windows": review_windows, "review_window_count": len(review_windows),
        "interpretation": "candidatos contextuais; não são penalidades e SLOWROLL é excluído",
    }


def audit_strategic_planner_diagnostics(entries: list[dict], player: str, report: dict) -> None:
    """Summarize shadow Planner decisions and explain INSUFFICIENT_EVIDENCE paths."""
    metrics = {
        "records": 0,
        "decision_counts": {},
        "insufficient_reason_counts": {},
        "candidate_generation_reason_counts": {},
        "candidate_generation_rejections": {},
        "insufficient_with_anchor": 0,
        "insufficient_without_anchor": 0,
        "insufficient_current_viability_counts": {},
        "samples": [],
        "interpretation": (
            "Anchor/current confidence are score-derived, uncalibrated diagnostics; "
            "they are not probabilities. Repeated action snapshots are observations, "
            "not independent strategic reviews."
        ),
    }
    decision_counts = Counter()
    reason_counts = Counter()
    generation_reasons = Counter()
    rejection_totals = Counter()
    for entry in _ordered_entries(entries):
        if not isinstance(entry, dict) or entry.get("event_type") not in (
            "match_started", "action", "round_finished"
        ):
            continue
        payload = entry.get("payload") or {}
        state = payload.get("state_after") or payload.get("state") or payload.get("state_before") or {}
        shadow = state.get("shadow_planning") if isinstance(state, dict) else None
        if not isinstance(shadow, dict) or shadow.get("strategic_decision_name") is None:
            continue
        metrics["records"] += 1
        decision = str(shadow.get("strategic_decision_name") or "UNKNOWN")
        decision_counts[decision] += 1
        generation_reason = str(shadow.get("candidate_generation_reason") or "unavailable")
        generation_reasons[generation_reason] += 1
        for key in (
            "anchors_considered", "rejected_cost_below_four",
            "rejected_missing_champion_definition", "rejected_empty_trait",
            "rejected_duplicate_direction", "rejected_direction_limit",
            "rejected_empty_plan", "rejected_anchor_not_in_plan", "candidates_generated",
        ):
            try:
                rejection_totals[key] += int(shadow.get(key) or 0)
            except (TypeError, ValueError):
                pass
        if decision != "INSUFFICIENT_EVIDENCE":
            continue
        path_reason = str(shadow.get("decision_path_reason") or "unavailable")
        reason_counts[path_reason] += 1
        has_anchor = bool(shadow.get("has_anchor_candidate"))
        metrics["insufficient_with_anchor" if has_anchor else "insufficient_without_anchor"] += 1
        current_viable = shadow.get("current_direction_viable")
        if current_viable is not None:
            key = "viable" if bool(current_viable) else "not_viable"
            metrics["insufficient_current_viability_counts"][key] = (
                metrics["insufficient_current_viability_counts"].get(key, 0) + 1
            )
        if len(metrics["samples"]) < 30:
            metrics["samples"].append({
                "round": get_round(entry), "step": entry.get("step"),
                "decision_path_reason": path_reason,
                "candidate_generation_reason": generation_reason,
                "current_direction": state.get("comp_direction"),
                "current_direction_viable": shadow.get("current_direction_viable"),
                "current_direction_score": shadow.get("current_direction_score"),
                "best_anchor_score": shadow.get("best_anchor_score"),
                "alternative_advantage": shadow.get("alternative_advantage"),
                "minimum_adapt_advantage": shadow.get("minimum_adapt_advantage"),
                "required_pivot_advantage": shadow.get("required_pivot_advantage"),
                "anchor_confidence": shadow.get("anchor_confidence"),
                "current_direction_confidence": shadow.get("current_direction_confidence"),
                "has_anchor_candidate": has_anchor,
            })
    metrics["decision_counts"] = dict(decision_counts)
    metrics["insufficient_reason_counts"] = dict(reason_counts)
    metrics["candidate_generation_reason_counts"] = dict(generation_reasons)
    metrics["candidate_generation_rejections"] = dict(rejection_totals)
    report.setdefault("strategic_planner_metrics", {})[player] = metrics


def audit_composition_direction_changes(entries: list[dict], player: str, report: dict) -> None:
    """Measure direction transitions with observable strength/synergy/board/fit gains."""
    metrics = {
        "direction_changes": 0,
        "changes_with_measurable_gain": 0,
        "changes_without_measurable_gain": 0,
        "details": [],
        "interpretation": (
            "Without measurable gain means the available log fields did not show a gain; "
            "it is a review signal, not proof that the strategic transition was wrong."
        ),
    }
    for entry in _ordered_entries(entries):
        if not isinstance(entry, dict) or entry.get("event_type") != "action":
            continue
        payload = entry.get("payload") or {}
        diagnostics = payload.get("composition_diagnostics") or {}
        event = diagnostics.get("direction_event")
        before = payload.get("state_before") or {}
        after = payload.get("state_after") or {}
        if not isinstance(event, dict):
            before_direction = str(before.get("comp_direction") or before.get("composition_direction") or "").strip()
            after_direction = str(after.get("comp_direction") or after.get("composition_direction") or "").strip()
            if not before_direction or not after_direction or before_direction == after_direction:
                continue
            event = {
                "from": before_direction, "to": after_direction,
                "reason": "state_transition_fallback",
                "was_locked": before.get("composition_locked"),
                "from_strength": before.get("composition_strength"),
            }

        def numeric_delta(after_state: dict, before_state: dict, key: str, before_fallback=None):
            left = after_state.get(key)
            right = before_state.get(key) if before_fallback is None else before_fallback
            if left is None or right is None:
                return None
            try:
                return float(left) - float(right)
            except (TypeError, ValueError):
                return None

        strength_delta = numeric_delta(
            after, before, "composition_strength",
            event.get("from_strength") if event.get("from_strength") is not None else None,
        )
        board_delta = numeric_delta(after, before, "board_power")
        synergy_delta = numeric_delta(after, before, "synergy_score")
        economic = payload.get("economic_diagnostics") or {}
        synergy_milestones = economic.get("synergy_milestones_changed") or {}
        fit = diagnostics.get("unit_fit") or {}
        compatibility_gain = (
            str(payload.get("action_name", "")).upper() == "BUY"
            and (bool(fit.get("core_unit_match")) or float(fit.get("focus_fit_score", 0.0) or 0.0) > 0.0)
        )
        measurable_gain = (
            (strength_delta is not None and strength_delta > 1e-6)
            or (board_delta is not None and board_delta > 1e-6)
            or (synergy_delta is not None and synergy_delta > 1e-6)
            or bool(synergy_milestones) or compatibility_gain
        )
        metrics["direction_changes"] += 1
        metrics["changes_with_measurable_gain"] += int(measurable_gain)
        metrics["changes_without_measurable_gain"] += int(not measurable_gain)
        metrics["details"].append({
            "step": entry.get("step"),
            "round": get_round(entry),
            "from": event.get("from"),
            "to": event.get("to"),
            "reason": event.get("reason"),
            "was_locked": event.get("was_locked"),
            "strength_delta": round(strength_delta, 4) if strength_delta is not None else None,
            "board_power_delta": round(board_delta, 4) if board_delta is not None else None,
            "synergy_delta": round(synergy_delta, 4) if synergy_delta is not None else None,
            "synergy_milestones_changed": synergy_milestones,
            "compatibility_gain": compatibility_gain,
            "measurable_gain": measurable_gain,
        })
    if metrics["direction_changes"]:
        metrics["rate_without_measurable_gain"] = round(
            metrics["changes_without_measurable_gain"] / metrics["direction_changes"], 4
        )
        no_gain_streak = []
        for detail in metrics["details"]:
            if not detail["measurable_gain"]:
                no_gain_streak.append(detail)
            else:
                no_gain_streak = []
            if len(no_gain_streak) == 3:
                tail = no_gain_streak[-3:]
                add_issue(report, "MEDIUM", "COMP_DIRECTION_CHANGES_WITHOUT_GAIN", player,
                          tail[-1]["round"], tail[-1]["step"],
                          "Três mudanças consecutivas de composição sem ganho mensurável nos campos registrados; revisar se a IA está perseguindo comps sem evidência.",
                          {"transitions": [{"step": x["step"], "from": x["from"], "to": x["to"],
                                            "reason": x["reason"], "strength_delta": x["strength_delta"],
                                            "board_power_delta": x["board_power_delta"],
                                            "synergy_delta": x["synergy_delta"]} for x in tail]})
                if len(no_gain_streak) > 3:
                    no_gain_streak = no_gain_streak[-3:]
        report.setdefault("composition_direction_metrics", {})[player] = metrics


def _board_eval_snapshot_valid(state: dict) -> bool:
    """Cached structural fields are trusted only when their total matches live score."""
    try:
        return (state.get("board_structural_score") is not None
                and state.get("board_quality_score") is not None
                and state.get("positioning_score") is not None
                and abs(float(state["board_quality_score"])
                        - float(state["positioning_score"])) <= 1e-5)
    except (TypeError, ValueError):
        return False


def audit_board_quality(entries: list[dict], player: str, report: dict) -> None:
    """Aggregate native positional and structural diagnostics exposed by AuditSnapshot."""
    actions = (entry for entry in _ordered_entries(entries)
               if isinstance(entry, dict) and entry.get("event_type") == "action"
               and isinstance((entry.get("payload") or {}).get("state_after"), dict))
    totals = {
        "actions_with_metrics": 0, "positive_quality_delta": 0,
        "negative_quality_delta": 0, "neutral_quality_delta": 0,
        "quality_delta_sum": 0.0, "positional_delta_sum": 0.0,
        "positional_delta_samples": 0, "structural_delta_sum": 0.0,
        "structural_samples": 0, "structural_score_sum": 0.0,
        "positional_samples": 0, "role_diagnostic_samples": 0,
        "positional_score_sum": 0.0, "exposed_carries_sum": 0,
        "frontline_count_sum": 0, "isolated_frontline_count_sum": 0,
        "important_bench_units_unplayed_sum": 0,
        "positive_combat_outcomes": 0, "negative_combat_outcomes": 0,
        "quality_delta_when_combat_reward_positive": 0.0,
        "quality_delta_when_combat_reward_negative": 0.0,
        "positive_combat_samples": 0, "negative_combat_samples": 0,
        "by_action": {},
    }
    by_action = defaultdict(lambda: {
        "actions": 0, "quality_delta_sum": 0.0, "positive_gains": 0,
        "structural_delta_sum": 0.0, "structural_samples": 0,
    })
    combat_round_samples = []
    for entry in actions:
        payload = entry.get("payload") or {}
        before = payload.get("state_before") or {}
        after = payload.get("state_after") or {}
        # positioning_score is recalculated from the live board in AuditSnapshot.
        # Cached board_quality fields were historically left at default zeroes.
        score_after_raw = after.get("positioning_score")
        score_before_raw = before.get("positioning_score")
        if score_after_raw is None or score_before_raw is None:
            continue
        try:
            score_after = float(score_after_raw)
            score_before = float(score_before_raw)
            delta = score_after - score_before
            combat = float(payload.get("combat_reward", 0.0) or 0.0)
        except (TypeError, ValueError):
            continue
        action_name = str(payload.get("action_name", "UNKNOWN"))
        bucket = by_action[action_name]
        bucket["actions"] += 1
        bucket["quality_delta_sum"] += delta
        bucket["positive_gains"] += int(delta > 1e-6)
        totals["actions_with_metrics"] += 1
        totals["quality_delta_sum"] += delta
        if delta > 1e-6:
            totals["positive_quality_delta"] += 1
        elif delta < -1e-6:
            totals["negative_quality_delta"] += 1
        else:
            totals["neutral_quality_delta"] += 1

        positional_after_raw = after.get("board_positional_score")
        positional_before_raw = before.get("board_positional_score")
        if positional_after_raw is not None and positional_before_raw is not None:
            try:
                totals["positional_delta_sum"] += float(positional_after_raw) - float(positional_before_raw)
                totals["positional_delta_samples"] += 1
            except (TypeError, ValueError):
                pass

        structural_after = after.get("board_structural_score")
        structural_before_raw = before.get("board_structural_score")
        if _board_eval_snapshot_valid(after) and _board_eval_snapshot_valid(before):
            try:
                structural_after = float(structural_after)
                structural_before = float(structural_before_raw)
            except (TypeError, ValueError):
                structural_after = None
            if structural_after is not None:
                structural_delta = structural_after - structural_before
                totals["structural_samples"] += 1
                totals["structural_score_sum"] += structural_after
                totals["structural_delta_sum"] += structural_delta
                bucket["structural_samples"] += 1
                bucket["structural_delta_sum"] += structural_delta
        if _board_eval_snapshot_valid(after):
            totals["positional_samples"] += 1
            totals["role_diagnostic_samples"] += 1
            for field, total_key in (
                ("board_positional_score", "positional_score_sum"),
                ("board_exposed_carries", "exposed_carries_sum"),
                ("board_frontline_count", "frontline_count_sum"),
                ("board_isolated_frontline_count", "isolated_frontline_count_sum"),
                ("board_important_bench_units_unplayed", "important_bench_units_unplayed_sum"),
            ):
                value = after.get(field)
                if value is not None:
                    try:
                        totals[total_key] += float(value)
                    except (TypeError, ValueError):
                        pass
        if combat > 1e-6:
            totals["positive_combat_outcomes"] += 1
            totals["quality_delta_when_combat_reward_positive"] += delta
            totals["positive_combat_samples"] += 1
        elif combat < -1e-6:
            totals["negative_combat_outcomes"] += 1
            totals["quality_delta_when_combat_reward_negative"] += delta
            totals["negative_combat_samples"] += 1

    for entry in entries:
        if not isinstance(entry, dict) or entry.get("event_type") != "round_finished":
            continue
        payload = entry.get("payload") or {}
        before = payload.get("state_before") or {}
        reward_components = payload.get("reward_components") or {}
        combat_raw = reward_components.get("combat", payload.get("combat_reward"))
        structural_raw = before.get("board_structural_score")
        positional_raw = before.get("board_positional_score", before.get("positioning_score"))
        if combat_raw is None or (structural_raw is None and positional_raw is None):
            continue
        try:
            combat_value = float(combat_raw)
            structural_value = float(structural_raw) if structural_raw is not None else None
            positional_value = float(positional_raw) if positional_raw is not None else None
        except (TypeError, ValueError):
            continue
        combat_round_samples.append({
            "round": get_round(entry), "step": entry.get("step"),
            "combat_reward": combat_value, "structural_score_before": structural_value,
            "positional_score_before": positional_value,
            "outcome": "positive" if combat_value > 1e-6 else "negative" if combat_value < -1e-6 else "neutral",
        })

    def pearson(samples, key):
        pairs = [(item[key], item["combat_reward"]) for item in samples if item.get(key) is not None]
        if len(pairs) < 3:
            return None
        xs, ys = [p[0] for p in pairs], [p[1] for p in pairs]
        mean_x, mean_y = sum(xs) / len(xs), sum(ys) / len(ys)
        numerator = sum((x - mean_x) * (y - mean_y) for x, y in pairs)
        denom_x = sum((x - mean_x) ** 2 for x in xs) ** 0.5
        denom_y = sum((y - mean_y) ** 2 for y in ys) ** 0.5
        return numerator / (denom_x * denom_y) if denom_x > 1e-12 and denom_y > 1e-12 else None

    for label in ("positive", "negative"):
        subset = [item for item in combat_round_samples if item["outcome"] == label]
        for field, output in (("structural_score_before", "structural"), ("positional_score_before", "positional")):
            values = [item[field] for item in subset if item.get(field) is not None]
            totals[f"mean_{output}_score_before_{label}_combat"] = sum(values) / len(values) if values else None
    totals["combat_round_samples"] = len(combat_round_samples)
    totals["structural_combat_correlation"] = pearson(combat_round_samples, "structural_score_before")
    totals["positional_combat_correlation"] = pearson(combat_round_samples, "positional_score_before")
    totals["combat_round_details"] = combat_round_samples

    n = totals["actions_with_metrics"]
    structural_n = totals["structural_samples"]
    totals["mean_quality_delta"] = totals["quality_delta_sum"] / n if n else 0.0
    positional_delta_n = totals["positional_delta_samples"]
    totals["mean_positional_delta"] = (
        totals["positional_delta_sum"] / positional_delta_n if positional_delta_n else None
    )
    totals["mean_structural_delta"] = totals["structural_delta_sum"] / structural_n if structural_n else None
    totals["mean_structural_score"] = totals["structural_score_sum"] / structural_n if structural_n else None
    positional_n = totals["positional_samples"]
    role_n = totals["role_diagnostic_samples"]
    totals["mean_positional_score"] = (
        totals["positional_score_sum"] / positional_n if positional_n else None
    )
    for key in ("exposed_carries_sum", "frontline_count_sum",
                "isolated_frontline_count_sum", "important_bench_units_unplayed_sum"):
        totals["mean_" + key.removesuffix("_sum")] = totals[key] / role_n if role_n else None
    for label, sample_count, key in (
        ("mean_quality_delta_when_combat_reward_positive", totals["positive_combat_samples"],
         "quality_delta_when_combat_reward_positive"),
        ("mean_quality_delta_when_combat_reward_negative", totals["negative_combat_samples"],
         "quality_delta_when_combat_reward_negative"),
    ):
        totals[label] = totals[key] / sample_count if sample_count else 0.0
    totals["structural_metrics_available"] = structural_n > 0
    totals["by_action"] = {
        name: {
            **values,
            "mean_quality_delta": values["quality_delta_sum"] / values["actions"]
                if values["actions"] else 0.0,
            "mean_structural_delta": values["structural_delta_sum"] / values["structural_samples"]
                if values["structural_samples"] else None,
        }
        for name, values in sorted(by_action.items())
    }
    report.setdefault("board_quality_metrics", {})[player] = totals


def _occupied_item_units(state: dict, location: str) -> list[dict]:
    """Item snapshots may omit champion names; occupancy is sufficient here."""
    result = []
    values = state.get(location) or []
    if not isinstance(values, list):
        return result
    for item in values:
        candidates = item if isinstance(item, list) else [item]
        for unit in candidates:
            if isinstance(unit, dict) and unit.get("occupied", True):
                result.append(unit)
    return result


def audit_item_state(entries: list[dict], player: str, report: dict) -> None:
    """Audit equipped items, loose components and item-bag state from native snapshots."""
    snapshots = 0
    evidence_snapshots = 0
    equipped_observations = 0
    item_ids_seen = set()
    component_ids_seen = set()
    bag_item_ids_seen = set()
    item_events = Counter()
    anvil_decisions = []
    component_rounds = defaultdict(set)
    component_observations = Counter()
    craft_actions = 0
    successful_crafts = 0
    craft_actions_without_observed_conversion = 0
    final = None
    peaks = {"equipped": 0, "bag": 0, "components": 0}

    def ids_from_unit(unit: dict) -> list[str]:
        values = unit.get("items", unit.get("equipped_items", unit.get("item_ids", [])))
        if not isinstance(values, list):
            return []
        result = []
        for value in values:
            if isinstance(value, str) and value:
                result.append(value)
            elif isinstance(value, dict):
                item_id = value.get("id", value.get("api_name", value.get("apiName", value.get("name"))))
                if isinstance(item_id, str) and item_id:
                    result.append(item_id)
        return result

    ordered = (entry for entry in _ordered_entries(entries)
               if isinstance(entry, dict) and entry.get("event_type") in ("action", "round_finished"))
    for entry in ordered:
        payload = entry.get("payload") or {}
        state = payload.get("state_after") or {}
        if not isinstance(state, dict) or state.get("alive") is False or state.get("eliminated"):
            continue
        snapshots += 1
        board = _occupied_item_units(state, "board")
        bench = _occupied_item_units(state, "bench")
        has_unit_item_fields = any(
            any(key in unit for key in ("items", "equipped_items", "item_ids"))
            for unit in board + bench
        )
        bag = state.get("item_inventory", state.get("item_inventory_after"))
        components = state.get("item_components", state.get("item_components_after"))
        has_bag_fields = isinstance(bag, list) or isinstance(components, list)
        equipped = [item for unit in board + bench for item in ids_from_unit(unit)]
        if has_unit_item_fields or has_bag_fields:
            evidence_snapshots += 1
        if has_unit_item_fields:
            equipped_observations += 1
        item_ids_seen.update(equipped)
        if isinstance(bag, list):
            bag_item_ids_seen.update(str(value) for value in bag if isinstance(value, str))
        if isinstance(components, list):
            component_ids_seen.update(str(value) for value in components if isinstance(value, str))
            for value in components:
                component_rounds[str(value)].add(get_round(entry))
                component_observations[str(value)] += 1
        item_audit = payload.get("item_audit") or {}
        decision = item_audit.get("decision") or {}
        if decision.get("operation") == "craft_and_equip" or payload.get("action_name") == "CRAFT_AND_EQUIP":
            craft_actions += 1
            item_before = item_audit.get("before") or {}
            item_after = item_audit.get("after") or {}
            components_before = item_before.get("components") or []
            components_after = item_after.get("components") or []
            equipped_before = item_before.get("equipped") or []
            equipped_after = item_after.get("equipped") or []
            if len(components_after) < len(components_before) and len(equipped_after) > len(equipped_before):
                successful_crafts += 1
            else:
                craft_actions_without_observed_conversion += 1
        if decision.get("is_anvil_choice"):
            options = decision.get("anvil_options_before") or []
            selected = (decision.get("selected_id") or decision.get("selected_item_id")
                        or decision.get("selected_component_id"))
            option_ids = [
                str(value.get("id") or value.get("api_name") or value.get("apiName") or value.get("name"))
                if isinstance(value, dict) else str(value)
                for value in options
            ]
            valid = bool(options and selected is not None and str(selected) in option_ids)
            record = {
                "round": get_round(entry), "step": entry.get("step"),
                "kind": decision.get("anvil_kind"), "options": option_ids,
                "selected": selected, "selection_in_options": valid if options and selected is not None else None,
                "item_fit": decision.get("item_fit"),
                "estimated_immediate_strength": decision.get("estimated_immediate_strength"),
                "role_alignment": decision.get("role_alignment"),
                "assignment_reward": decision.get("assignment_reward"),
                "target": decision.get("target"),
            }
            anvil_decisions.append(record)
            if record["selection_in_options"] is False:
                add_issue(report, "HIGH", "ANVIL_SELECTION_NOT_IN_OPTIONS", player,
                          get_round(entry), entry.get("step"),
                          "A bigorna registrou uma seleção que não aparece nas opções disponíveis.",
                          record)
        bag_count = len(bag) if isinstance(bag, list) else 0
        component_count = len(components) if isinstance(components, list) else 0
        peaks["equipped"] = max(peaks["equipped"], len(equipped))
        peaks["bag"] = max(peaks["bag"], bag_count)
        peaks["components"] = max(peaks["components"], component_count)
        final = {
            "board_equipped_items": sum(len(ids_from_unit(unit)) for unit in board),
            "bench_equipped_items": sum(len(ids_from_unit(unit)) for unit in bench),
            "bag_item_count": bag_count,
            "component_count": component_count,
            "board_units_with_items": sum(bool(ids_from_unit(unit)) for unit in board),
            "bench_units_with_items": sum(bool(ids_from_unit(unit)) for unit in bench),
        }
        events = payload.get("engine_events", payload.get("events", []))
        if isinstance(events, list):
            for event in events:
                value = event if isinstance(event, str) else json.dumps(event, ensure_ascii=False)
                for token in ("COMPONENT_LOOT_GRANTED", "COMPONENT_ANVIL_GRANTED",
                              "COMPLETED_ITEM_ANVIL_GRANTED", "ITEM_EQUIPPED",
                              "ITEM_CRAFTED", "ITEM_RETURNED"):
                    if token in value:
                        item_events[token] += 1


    # Run the catalog-backed decision audit on the same ordered player events.
    # This remains diagnostic-only and fails closed when native projections are absent.
    try:
        try:
            from scripts.audit_item_opportunities import audit_item_opportunities
        except ImportError:
            from audit_item_opportunities import audit_item_opportunities
        catalog_path = Path(__file__).resolve().parents[1] / "data" / "itens.json"
        with catalog_path.open("r", encoding="utf-8") as catalog_stream:
            active_item_catalog = json.load(catalog_stream)
        opportunity_rows = []
        for event in _ordered_entries(entries):
            if not isinstance(event, dict) or event.get("event_type") not in ("action", "round_finished"):
                continue
            event_payload = event.get("payload") or {}
            if not isinstance(event_payload, dict):
                continue
            opportunity_rows.append({
                "player_id": player,
                "round": get_round(event),
                "selected_action": event_payload.get("selected_action", event_payload.get("action")),
                "action_name": event_payload.get("action_name"),
                "state_before": event_payload.get("state_before") or {},
                "state_after": event_payload.get("state_after") or {},
                "payload": event_payload,
            })
        opportunity_audit = audit_item_opportunities(opportunity_rows, active_item_catalog)
        opportunity_audit["observation_count"] = len(opportunity_audit.get("observations", []))
        opportunity_audit["observations"] = opportunity_audit.get("observations", [])[:50]
        report.setdefault("item_opportunity_metrics", {})[player] = opportunity_audit
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        report.setdefault("item_opportunity_metrics", {})[player] = {
            "status": "inconclusive",
            "reason": f"item_opportunity_audit_unavailable:{type(exc).__name__}",
            "detail": str(exc),
        }

    report.setdefault("item_state_metrics", {})[player] = {
        "snapshots": snapshots,
        "snapshots_with_item_evidence": evidence_snapshots,
        "equipped_item_observations": equipped_observations,
        "item_evidence_available": evidence_snapshots > 0,
        "distinct_equipped_item_ids": sorted(item_ids_seen),
        "distinct_bag_item_ids": sorted(bag_item_ids_seen),
        "distinct_component_ids": sorted(component_ids_seen),
        "peak_equipped_items": peaks["equipped"],
        "peak_bag_items": peaks["bag"],
        "peak_components": peaks["components"],
        "final_snapshot": final,
        "item_events": dict(item_events),
        "anvil_decisions": anvil_decisions,
        "anvil_choices": len(anvil_decisions),
        "craft_actions": craft_actions,
        "successful_crafts": successful_crafts,
        "craft_actions_without_observed_conversion": craft_actions_without_observed_conversion,
        "components_persisted_multiple_rounds": [
            component for component, rounds in sorted(component_rounds.items())
            if len(rounds) >= 2
        ],
        "component_observations": dict(component_observations),
        "component_conversion_review": bool(component_ids_seen and craft_actions == 0),
        "component_conversion_interpretation": (
            "componentes sem ação de craft observada merecem revisão; sem catálogo de receitas e contexto da partida, "
            "não se presume que havia combinação viável ou que guardar era errado"
        ),
    }


def audit_team_progression(entries: list[dict], player: str, report: dict) -> None:
    """Track separate board strength, bench potential, upgrades, synergies and economy by stage."""
    try:
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
    except ImportError:
        from partitioned_artifacts import DiskBackedJsonEntries
    actions = (entry for entry in _ordered_entries(entries)
               if isinstance(entry, dict) and entry.get("event_type") in ("action", "round_finished")
               and isinstance((entry.get("payload") or {}).get("state_after"), dict))
    stages = {}
    purchase_classes = Counter()
    purchase_records = DiskBackedJsonEntries()
    direction_changes = 0
    positioning_improved = positioning_worsened = 0
    gold_spent_total = 0
    previous_direction = None
    final_state = {}
    final_placement = None
    final_observed_state = {}
    final_observed_entry = {}
    for entry in actions:
        payload = entry.get("payload") or {}
        before, after = payload.get("state_before") or {}, payload.get("state_after") or {}
        final_observed_state = dict(after)
        final_observed_entry = entry
        snap_before = payload.get("strategic_snapshot_before") or (payload.get("economic_diagnostics") or {}).get("strategic_snapshot_before") or {}
        snap_after = payload.get("strategic_snapshot_after") or (payload.get("economic_diagnostics") or {}).get("strategic_snapshot_after") or {}
        if not snap_after:
            # Backward-compatible fallback for older logs: keep reserve power separate.
            board = _occupied_units(after, "board")
            bench = _occupied_units(after, "bench")
            snap_after = {
                "board_strength": _board_power(after),
                "bench_potential_strength": sum(float(u.get("impact", 0.0) or 0.0) for u in bench),
                "board_unit_count": len(board), "bench_unit_count": len(bench),
                "board_two_star_or_higher": sum(int(u.get("star", 1) or 1) >= 2 for u in board),
                "board_three_star": sum(int(u.get("star", 1) or 1) >= 3 for u in board),
                "combined_pair_count": _pair_count(after),
                "active_synergies": {
                    str(k): int(v or 0) for k, v in (after.get("active_traits") or {}).items()
                },
                "gold": after.get("gold"), "level": after.get("level"),
                "positioning_quality": after.get("positioning_score"),
                "composition_direction": after.get("comp_direction"),
                "composition_focus": after.get("comp_focus"),
                "board_occupancy": len(board) / max(1, len(after.get("board") or [])),
            }
        stage_key = f"{entry.get('stage', '?')}-{entry.get('round_in_stage', '?')}"
        stage = stages.setdefault(stage_key, {
            "stage": stage_key, "actions": 0, "gold_spent": 0, "purchases": 0,
            "purchase_marginal_classes": {}, "board_strength_start": None, "board_strength_end": None,
            "bench_potential_start": None, "bench_potential_end": None,
            "board_two_star_start": None, "board_two_star_end": None,
            "board_three_star_start": None, "board_three_star_end": None,
            "pairs_start": None, "pairs_end": None, "board_occupancy_start": None,
            "board_occupancy_end": None, "gold_start": None, "gold_end": None,
            "level_start": None, "level_end": None, "positioning_delta_sum": 0.0,
            "positioning_samples": 0, "combat_reward_sum": 0.0, "combat_samples": 0,
            "synergy_milestones_reached": [], "synergy_milestones_lost": [],
            "composition_changes": [], "board_strength_delta": 0.0,
            "bench_potential_delta": 0.0,
        })
        current = snap_after
        initial = snap_before or current
        if after.get("placement") is not None:
            final_placement = after.get("placement")
        elif payload.get("placement") is not None:
            final_placement = payload.get("placement")
        stage["actions"] += 1
        if stage["board_strength_start"] is None:
            stage["board_strength_start"] = float(initial.get("board_strength", _board_power(before)) or 0.0)
            stage["bench_potential_start"] = float(initial.get("bench_potential_strength", 0.0) or 0.0)
            stage["board_two_star_start"] = int(initial.get("board_two_star_or_higher", 0) or 0)
            stage["board_three_star_start"] = int(initial.get("board_three_star", 0) or 0)
            stage["pairs_start"] = int(initial.get("combined_pair_count", _pair_count(before)) or 0)
            stage["board_occupancy_start"] = float(initial.get("board_occupancy", 0.0) or 0.0)
            stage["gold_start"] = initial.get("gold", before.get("gold"))
            stage["level_start"] = initial.get("level", before.get("level"))
        old_board = float(initial.get("board_strength", _board_power(before)) or 0.0)
        new_board = float(current.get("board_strength", _board_power(after)) or 0.0)
        old_bench = float(initial.get("bench_potential_strength", 0.0) or 0.0)
        new_bench = float(current.get("bench_potential_strength", 0.0) or 0.0)
        stage["board_strength_delta"] += new_board - old_board
        stage["bench_potential_delta"] += new_bench - old_bench
        stage["board_strength_end"] = new_board
        stage["bench_potential_end"] = new_bench
        stage["board_two_star_end"] = int(current.get("board_two_star_or_higher", 0) or 0)
        stage["board_three_star_end"] = int(current.get("board_three_star", 0) or 0)
        stage["pairs_end"] = int(current.get("combined_pair_count", _pair_count(after)) or 0)
        stage["board_occupancy_end"] = float(current.get("board_occupancy", 0.0) or 0.0)
        stage["gold_end"] = current.get("gold", after.get("gold"))
        stage["level_end"] = current.get("level", after.get("level"))
        econ = payload.get("economic_diagnostics") or {}
        cost = max(0, int(econ.get("action_cost", 0) or 0))
        stage["gold_spent"] += cost
        gold_spent_total += cost
        action_name = str(payload.get("action_name") or "")
        if action_name == "BUY":
            stage["purchases"] += 1
            marginal = payload.get("purchase_marginal_value") or econ.get("purchase_marginal_value") or {}
            classification = str(marginal.get("classification") or "UNCLASSIFIED")
            classes = stage["purchase_marginal_classes"]
            classes[classification] = classes.get(classification, 0) + 1
            purchase_classes[classification] += 1
            purchase_records.append({
                "step": entry.get("step"), "round": get_round(entry),
                "classification": classification, "champion": econ.get("purchased_champion"),
                "board_strength_delta": marginal.get("board_strength_delta", new_board - old_board),
                "bench_potential_delta": marginal.get("bench_potential_delta", new_bench - old_bench),
                "composition_direction": current.get("composition_direction", after.get("comp_direction")),
            })
        position_delta = float(current.get("positioning_quality", after.get("positioning_score", 0.0)) or 0.0) - float(
            initial.get("positioning_quality", before.get("positioning_score", 0.0)) or 0.0
        )
        stage["positioning_delta_sum"] += position_delta
        stage["positioning_samples"] += 1
        positioning_improved += int(position_delta > 1e-6)
        positioning_worsened += int(position_delta < -1e-6)
        combat = payload.get("combat_reward")
        if isinstance(combat, (int, float)):
            stage["combat_reward_sum"] += float(combat)
            stage["combat_samples"] += 1
        old_synergies = initial.get("active_synergies") or {}
        new_synergies = current.get("active_synergies") or {}
        for trait in sorted(set(old_synergies) | set(new_synergies)):
            old_level, new_level = int(old_synergies.get(trait, 0) or 0), int(new_synergies.get(trait, 0) or 0)
            if new_level > old_level:
                stage["synergy_milestones_reached"].append({"trait": trait, "from": old_level, "to": new_level, "step": entry.get("step")})
            elif new_level < old_level:
                stage["synergy_milestones_lost"].append({"trait": trait, "from": old_level, "to": new_level, "step": entry.get("step")})
        direction = current.get("composition_direction", after.get("comp_direction"))
        if direction != previous_direction and direction and previous_direction is not None:
            direction_changes += 1
            stage["composition_changes"].append({"step": entry.get("step"), "from": previous_direction, "to": direction,
                                                 "focus": current.get("composition_focus", after.get("comp_focus"))})
        if direction:
            previous_direction = direction
        if after.get("alive") is not False and not after.get("eliminated"):
            final_state = after
    for values in stages.values():
        values["board_strength_delta"] = round(values["board_strength_delta"], 4)
        values["bench_potential_delta"] = round(values["bench_potential_delta"], 4)
        values["mean_positioning_delta"] = (
            values["positioning_delta_sum"] / values["positioning_samples"] if values["positioning_samples"] else 0.0
        )
        values["mean_combat_reward"] = (
            values["combat_reward_sum"] / values["combat_samples"] if values["combat_samples"] else 0.0
        )
    report.setdefault("team_progression_metrics", {})[player] = {
        "stages": stages,
        "purchase_marginal_classes": dict(purchase_classes),
        "purchase_records": purchase_records,
        "purchases": len(purchase_records),
        "gold_spent_total": gold_spent_total,
        "positioning_improved_actions": positioning_improved,
        "positioning_worsened_actions": positioning_worsened,
        "composition_direction_changes": direction_changes,
        "final_gold": final_state.get("gold"),
        "final_level": final_state.get("level"),
        "final_hp": final_state.get("hp"),
        "final_placement": final_placement if final_placement is not None else final_state.get("placement"),
        "terminal_hp": final_observed_state.get("hp"),
        "terminal_alive": final_observed_state.get("alive") if isinstance(final_observed_state.get("alive"), bool) else None,
        "terminal_eliminated": final_observed_state.get("eliminated") if isinstance(final_observed_state.get("eliminated"), bool) else None,
        "terminal_placement": final_observed_state.get("placement") if final_observed_state.get("placement") is not None else final_placement,
        "terminal_identity": {
            key: (final_observed_entry.get("payload") or {}).get(key, final_observed_entry.get(key))
            for key in ("player_id", "engine_instance_id", "engine_match_id", "episode_id", "decision_sequence", "player_decision_sequence")
            if (final_observed_entry.get("payload") or {}).get(key, final_observed_entry.get(key)) is not None
        },
        "terminal_capture": {
            key: final_observed_entry.get(key)
            for key in ("event_type", "sequence_id", "step", "stage", "round_in_stage")
            if final_observed_entry.get(key) is not None
        },
        "interpretation": "Bench strength and pairs are future potential, not current combat strength. Heuristic changes require validation against combat results.",
    }




def _audit_role(unit: dict) -> str:
    for key in ("role", "combat_role", "unit_role", "inferred_role", "profile_role", "class_role"):
        value = unit.get(key)
        if value is None:
            continue
        normalized = re.sub(r"[^a-z0-9]+", "", str(value).casefold())
        if any(token in normalized for token in ("tank", "tanker", "frontline", "guardian")):
            return "tank"
        if "assassin" in normalized:
            return "assassin"
        if any(token in normalized for token in ("carry", "marksman", "mage", "backline", "damage")):
            return "carry"
        if any(token in normalized for token in ("fighter", "bruiser", "warrior", "melee")):
            return "fighter"
    traits = unit.get("traits") or unit.get("synergies") or []
    if isinstance(traits, list):
        text_traits = " ".join(str(t.get("name", t) if isinstance(t, dict) else t) for t in traits).casefold()
        if any(token in text_traits for token in ("bruiser", "warden", "bastion", "sentinel")):
            return "tank_trait"
    return "unknown"


def _audit_row(slot: int, unit: dict, state: dict) -> int | None:
    from viewer.board_geometry import slot_to_coordinates

    for key in ("row", "board_row", "y", "_audit_row"):
        value = unit.get(key)
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value < 4:
            return value
    board = state.get("board")
    if isinstance(board, list) and len(board) == 28 and all(not isinstance(x, list) for x in board):
        try:
            return slot_to_coordinates(slot)[0]
        except ValueError:
            return None
    return None


def audit_positioning_and_composition(entries: list[dict], player: str, report: dict) -> None:
    """Flag role/row mismatches and core units absent across consecutive snapshots."""
    from viewer.board_geometry import frontline_rows_from_state
    from viewer.positioning_context import assess_positioning_context

    emitted_positions = set()
    missing_counts: Counter = Counter()
    positioning_metrics = report.setdefault("positioning_audit_metrics", {}).setdefault(
        player, {"snapshots_with_board": 0, "orientation_verified_snapshots": 0,
                 "orientation_inconclusive_snapshots": 0, "structural_review_alerts": 0,
                 "carry_protection_review_alerts": 0,
                 "tactical_threatened_units": 0, "tactical_clear_units": 0,
                 "tactical_inconclusive_units": 0}
    )
    missing_reported = set()
    for entry in _ordered_entries(entries):
        if not isinstance(entry, dict) or entry.get("event_type") not in ("action", "round_finished", "match_started"):
            continue
        payload = entry.get("payload") or {}
        state = payload.get("state_after") or payload.get("state") or {}
        if (not isinstance(state, dict) or not state
                or state.get("alive") is False or state.get("eliminated")):
            continue
        board_rows = []
        for slot, unit in [(slot, unit) for _, slot, unit in iter_units(state, ("board",))]:
            row = _audit_row(slot, unit, state)
            if row is not None:
                board_rows.append((slot, unit, row, _audit_role(unit)))
        frontline_rows = frontline_rows_from_state(state)
        if board_rows:
            positioning_metrics["snapshots_with_board"] += 1
            if frontline_rows is None:
                positioning_metrics["orientation_inconclusive_snapshots"] += 1
            else:
                positioning_metrics["orientation_verified_snapshots"] += 1
        tactical_by_slot = {}
        for slot, unit, row, role in board_rows:
            tactical = assess_positioning_context(unit, slot, state)
            tactical_by_slot[slot] = tactical
            metric_key = {
                "threatened": "tactical_threatened_units",
                "clear": "tactical_clear_units",
            }.get(tactical.get("status"), "tactical_inconclusive_units")
            positioning_metrics[metric_key] += 1
            if frontline_rows is None:
                continue
            ident = str(unit.get("uuid") or unit_name(unit))
            if row in frontline_rows and role == "carry":
                key = (ident, "carry_front")
                if key not in emitted_positions:
                    add_issue(report, "LOW", "CARRY_IN_FRONTLINE_REVIEW", player, get_round(entry), entry.get("step"),
                              f"Carry '{unit_name(unit)}' ocupa uma linha frontal; revisar ameaças e proteção antes de concluir que há erro tático.",
                              {"classification": "structural_review_only", "placement_verdict": "inconclusive",
                               "unit": unit_name(unit), "row": row, "slot": slot, "role": role,
                               "frontline_rows": list(frontline_rows),
                               "tactical_assessment": tactical_by_slot.get(slot),
                               "enemy_threat_evidence": tactical_by_slot.get(slot, {}).get("reason", "unavailable_in_snapshot"),
                               "range_evidence": (
                                   "available" if tactical_by_slot.get(slot, {}).get("attack_range") is not None
                                   else "unavailable_in_snapshot"
                               )})
                    positioning_metrics["structural_review_alerts"] += 1
                    emitted_positions.add(key)
            elif row not in frontline_rows and role in ("tank", "tank_trait"):
                key = (ident, "tank_back")
                if key not in emitted_positions:
                    add_issue(report, "LOW", "TANK_IN_BACKLINE_REVIEW", player, get_round(entry), entry.get("step"),
                              f"Tanque '{unit_name(unit)}' ocupa uma linha não frontal; revisar alcance e ameaças antes de concluir que há erro tático.",
                              {"classification": "structural_review_only", "placement_verdict": "inconclusive",
                               "unit": unit_name(unit), "row": row, "slot": slot, "role": role,
                               "frontline_rows": list(frontline_rows),
                               "tactical_assessment": tactical_by_slot.get(slot),
                               "enemy_threat_evidence": tactical_by_slot.get(slot, {}).get("reason", "unavailable_in_snapshot"),
                               "range_evidence": (
                                   "available" if tactical_by_slot.get(slot, {}).get("attack_range") is not None
                                   else "unavailable_in_snapshot"
                               )})
                    positioning_metrics["structural_review_alerts"] += 1
                    emitted_positions.add(key)
        if frontline_rows is not None:
            for slot, unit, row, role in board_rows:
                if role != "carry" or row in frontline_rows:
                    continue
                column = slot % 7
                adjacent_protectors = [
                    {"unit": unit_name(other), "slot": other_slot,
                     "row": other_row, "column": other_slot % 7, "role": other_role}
                    for other_slot, other, other_row, other_role in board_rows
                    if other_slot != slot
                    and other_role in ("tank", "tank_trait", "fighter")
                    and other_row < row
                    and row - other_row <= 1
                    and abs((other_slot % 7) - column) <= 1
                ]
                if adjacent_protectors:
                    continue
                ident = str(unit.get("uuid") or unit_name(unit))
                key = (ident, "carry_without_adjacent_frontline")
                if key in emitted_positions:
                    continue
                tactical_assessment = tactical_by_slot.get(slot) or {}
                tactical_status = tactical_assessment.get("status")
                placement_verdict = (
                    "confirmed_exposed" if tactical_status == "threatened"
                    else "tactically_clear" if tactical_status == "clear"
                    else "inconclusive"
                )
                classification = (
                    "tactical_exposure_confirmed" if placement_verdict == "confirmed_exposed"
                    else "structural_review_only" if placement_verdict == "inconclusive"
                    else "structurally_unprotected_but_threat_map_clear"
                )
                decision_evidence = {
                    "action": payload.get("action") or payload.get("action_name"),
                    "action_reward": payload.get("reward"),
                    "decision_sequence": payload.get("decision_sequence"),
                    "player_decision_sequence": payload.get("player_decision_sequence"),
                    "engine_match_id": payload.get("engine_match_id"),
                }
                add_issue(
                    report, "LOW", "CARRY_WITHOUT_ADJACENT_FRONTLINE_REVIEW",
                    player, get_round(entry), entry.get("step"),
                    f"Carry '{unit_name(unit)}' não tem tank/fighter adjacente em uma linha à frente; revisar alcance e ameaças antes de concluir que está exposto.",
                    {
                        "classification": classification,
                        "placement_verdict": placement_verdict,
                        "unit": unit_name(unit), "row": row, "column": column,
                        "slot": slot, "role": role,
                        "adjacent_frontline_protectors": adjacent_protectors,
                        "range_evidence": (
                            "available" if tactical_assessment.get("attack_range") is not None
                            else "unavailable_in_snapshot"
                        ),
                        "enemy_threat_evidence": tactical_assessment.get("reason", "unavailable_in_snapshot"),
                        "tactical_assessment": tactical_assessment,
                        "decision_evidence": decision_evidence,
                    },
                )
                positioning_metrics["structural_review_alerts"] += 1
                positioning_metrics["carry_protection_review_alerts"] += 1
                emitted_positions.add(key)
        if frontline_rows is not None and board_rows and any(role == "carry" for _, _, _, role in board_rows):
            if not any(row in frontline_rows and role in ("tank", "tank_trait", "fighter") for _, _, row, role in board_rows):
                key = (get_round(entry), "no_frontline")
                if key not in emitted_positions:
                    add_issue(report, "LOW", "NO_FRONTLINE_PROTECTION_REVIEW", player, get_round(entry), entry.get("step"),
                              "Não foi identificado tank/fighter na frontline validada; revisar ameaças, alcance e composição antes de concluir que falta proteção.",
                              {"classification": "structural_review_only",
                               "frontline_rows": list(frontline_rows),
                               "board_roles": [{"unit": unit_name(u), "row": row, "slot": slot, "role": role}
                                               for slot, u, row, role in board_rows],
                               "tactical_conclusion": "inconclusive",
                               "range_evidence": "unavailable_in_snapshot",
                               "enemy_threat_evidence": "unavailable_in_snapshot"})
                    positioning_metrics["structural_review_alerts"] += 1
                    emitted_positions.add(key)
        core = state.get("core_units") or state.get("comp_units") or state.get("core_champions") or []
        if isinstance(core, list):
            present = {re.sub(r"[^a-z0-9]+", "", unit_name(u).casefold())
                       for _, _, u in iter_units(state)}
            current_core = set()
            for value in core:
                name = unit_name(value) if isinstance(value, dict) else str(value).strip()
                if not name:
                    continue
                normalized = re.sub(r"[^a-z0-9]+", "", name.casefold())
                current_core.add(normalized)
                if normalized and normalized not in present:
                    missing_counts[normalized] += 1
                    if missing_counts[normalized] in (3, 8) and normalized not in missing_reported:
                        count = missing_counts[normalized]
                        add_issue(report, "HIGH" if count >= 8 else "MEDIUM", "CORE_UNIT_MISSING_REPEATEDLY",
                                  player, get_round(entry), entry.get("step"),
                                  f"Unidade core '{name}' ficou ausente do tabuleiro e banco em {count} snapshots consecutivos.",
                                  {"core_unit": name, "missing_snapshots": count,
                                   "comp_direction": state.get("comp_direction"), "comp_focus": state.get("comp_focus")})
                        missing_reported.add(normalized)
                else:
                    missing_counts.pop(normalized, None)
                    missing_reported.discard(normalized)
            # A core list that no longer includes a champion ends that missing-unit episode.
            for normalized in list(missing_counts):
                if normalized not in current_core:
                    missing_counts.pop(normalized, None)
                    missing_reported.discard(normalized)
        else:
            # No core metadata means the gap cannot be called consecutive.
            missing_counts.clear()
            missing_reported.clear()

def _decision_units(state: dict) -> dict[str, dict]:
    result = {}
    for location, slot, unit in iter_units(state):
        uid = str(unit.get("uuid") or "").strip()
        if uid:
            result[uid] = {"uuid": uid, "champion_id": unit_name(unit), "location": location,
                           "slot": slot, "star": int(unit.get("star", 1) or 1),
                           "items": list(unit.get("items") or unit.get("item_ids") or [])}
    return result


def _validate_action_from_mask(action: Any, mask: dict) -> bool | None:
    """Validate known action parameters against the exact pre-action conditional masks."""
    if not isinstance(action, (list, tuple)) or not action or not isinstance(mask, dict):
        return None
    try:
        action_type = int(action[0])
        type_mask = mask.get("type_mask") or []
        if action_type < 0 or action_type >= len(type_mask) or int(type_mask[action_type]) != 1:
            return False
        if action_type in (1, 2, 6):
            return True
        if action_type == 0:
            values, slot = mask.get("shop_mask") or [], int(action[1])
            return 0 <= slot < len(values) and int(values[slot]) == 1
        if action_type == 3:
            matrix, source, target = mask.get("bench_to_board_target_masks") or [], int(action[2]), int(action[3])
            return 0 <= source < len(matrix) and 0 <= target < len(matrix[source]) and int(matrix[source][target]) == 1
        if action_type == 4:
            matrix, source, target = mask.get("board_move_target_masks") or [], int(action[4]), int(action[5])
            return 0 <= source < len(matrix) and 0 <= target < len(matrix[source]) and int(matrix[source][target]) == 1
        if action_type == 5:
            values, slot = mask.get("bench_source_mask") or [], int(action[2])
            return 0 <= slot < len(values) and int(values[slot]) == 1
    except (IndexError, TypeError, ValueError, KeyError):
        return False
    # Item actions have multiple conditional stages; a partial mask is insufficient.
    return None


def audit_decision_context(entries: list[dict], player: str, report: dict) -> None:
    timeline = report.setdefault("decision_timeline", [])
    stats = report.setdefault("decision_audit_metrics", {}).setdefault(player, {
        "actions": 0, "mask_snapshots": 0, "mask_missing": 0, "chosen_type_enabled": 0,
        "chosen_type_disabled": 0, "full_action_validation_available": 0,
        "full_action_validation_failed": 0, "decision_state_complete": 0,
        "decision_state_missing": 0, "reward_channels_complete": 0,
        "reward_channels_partial": 0, "by_strategy_action": {}, "by_action": {},
        "by_strategy": {}, "unit_identity_observations": 0, "unit_additions": 0, "unit_removals": 0})
    for entry in _ordered_entries(entries):
        if not isinstance(entry, dict):
            continue
        p = entry.get("payload") or {}
        event_type = entry.get("event_type")
        if event_type == "round_finished":
            report.setdefault("round_outcome_timeline", []).append({
                "player": player,
                "round": get_round(entry),
                "step": entry.get("step"),
                "sequence_id": entry.get("sequence_id"),
                "engine_match_id": p.get("engine_match_id"),
                "episode_id": p.get("episode_id"),
                "engine_instance_id": p.get("engine_instance_id"),
                "decision_sequence": p.get("decision_sequence"),
                "player_decision_sequence": p.get("player_decision_sequence"),
                "state_after": p.get("state_after") or {},
                "source_payload": p,
                "combat_reward": p.get("combat_reward"),
                "reward": p.get("reward"),
                "placement": (p.get("state_after") or {}).get("placement"),
            })
            # The round boundary also carries the action that closed the round.
            # Keep the outcome record above and reconcile that action exactly once.
            if not p.get("action"):
                continue
        elif event_type != "action":
            continue
        before, after = p.get("state_before") or {}, p.get("state_after") or {}
        ctx, mask, rewards = p.get("decision_context") or {}, p.get("legal_action_audit") or {}, p.get("reward_components") or {}
        action_name = str(p.get("action_name") or mask.get("chosen_action_name") or "UNKNOWN")
        strategy = str(ctx.get("strategy") or before.get("strategy_name") or "UNKNOWN")
        stats["actions"] += 1
        for bucket, key in (("by_action", action_name), ("by_strategy", strategy), ("by_strategy_action", f"{strategy}::{action_name}")):
            stats[bucket][key] = stats[bucket].get(key, 0) + 1
        if isinstance(p.get("action_mask_before"), dict) and p["action_mask_before"]:
            stats["mask_snapshots"] += 1
        else:
            stats["mask_missing"] += 1
        if mask.get("chosen_type_enabled") is True:
            stats["chosen_type_enabled"] += 1
        elif mask.get("chosen_type_enabled") is False:
            stats["chosen_type_disabled"] += 1
            add_issue(report, "HIGH", "ACTION_TYPE_MASK_MISMATCH", player, get_round(entry), entry.get("step"),
                      "Ação com tipo desabilitado na máscara capturada antes da decisão.",
                      {"action": p.get("action"), "action_name": action_name, "strategy": strategy,
                       "legal_action_types": mask.get("legal_action_types")})
        full = mask.get("chosen_action_fully_validated")
        if full is None:
            raw_mask = mask.get("raw_mask")
            if not isinstance(raw_mask, dict):
                raw_mask = p.get("action_mask_before")
            full = _validate_action_from_mask(p.get("action"), raw_mask or {})
        if full is not None:
            stats["full_action_validation_available"] += 1
            if full is False:
                stats["full_action_validation_failed"] += 1
                add_issue(report, "HIGH", "ACTION_PARAMETER_MASK_MISMATCH", player, get_round(entry), entry.get("step"),
                          "Parâmetros da ação não correspondem à máscara condicional capturada.",
                          {"action": p.get("action"), "action_name": action_name,
                           "legal_action_audit": {k: v for k, v in mask.items() if k != "raw_mask"}})
        if all(ctx.get(k) is not None for k in ("hp", "level", "gold", "xp", "board_power")):
            stats["decision_state_complete"] += 1
        else:
            stats["decision_state_missing"] += 1
        if all(rewards.get(k) is not None for k in ("action", "combat", "placement", "returned_reward")):
            stats["reward_channels_complete"] += 1
        else:
            stats["reward_channels_partial"] += 1
        ub, ua = _decision_units(before), _decision_units(after)
        added = [ua[k] for k in sorted(ua.keys() - ub.keys())]
        removed = [ub[k] for k in sorted(ub.keys() - ua.keys())]
        if ub or ua:
            stats["unit_identity_observations"] += 1
            stats["unit_additions"] += len(added)
            stats["unit_removals"] += len(removed)
        timeline.append({
            "player": player, "step": entry.get("step"), "sequence_id": entry.get("sequence_id"),
            "player_decision_sequence": p.get("player_decision_sequence"),
            "decision_sequence": p.get("decision_sequence"),
            "engine_match_id": p.get("engine_match_id"),
            "episode_id": p.get("episode_id"),
            "engine_instance_id": p.get("engine_instance_id"),
            "composition_id": p.get("composition_id"),
            "composition_version": p.get("composition_version"),
            "round": get_round(entry), "timestamp": entry.get("timestamp"),
            "action": p.get("action"), "action_name": action_name, "strategy": strategy,
            "strategy_reason": ctx.get("strategy_reason") or before.get("strategy_reason"),
            "decision_context": ctx, "state_before": before, "state_after": after,
            "source_payload": p,
            "legal_action_audit": mask, "action_mask_before": p.get("action_mask_before"),
            "action_mask_after": p.get("action_mask_after"),
            "policy_diagnostics": p.get("policy_diagnostics") or {},
            "reward_components": rewards, "reward": p.get("reward"),
            "economic_diagnostics": p.get("economic_diagnostics") or {},
            "unit_changes": {"added": added, "removed": removed},
            "composition_diagnostics": p.get("composition_diagnostics") or {},
            "item_audit": p.get("item_audit") or {}})
    for key in ("by_action", "by_strategy", "by_strategy_action"):
        stats[key] = dict(sorted(stats[key].items()))




def _active_entries_before_elimination(
    entries, *, compact_in_place: bool = False
):
    """Keep active decisions, using a second disk-backed sequence for partitioned logs.

    The action causing elimination remains valid because state_before was alive.
    Its terminal state is not used as a living-player final economy snapshot.
    In-place compaction avoids retaining a second full list of large event payloads.
    """
    if callable(getattr(entries, "iter_sorted", None)):
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
        active = DiskBackedJsonEntries()
        eliminated = False
        ignored = 0
        for entry in entries.iter_sorted():
            if not isinstance(entry, dict):
                continue
            before, after = get_state(entry, "state_before"), get_state(entry, "state_after")
            context = (entry.get("payload") or {}).get("decision_context") or {}
            before_alive = before.get("alive", context.get("alive"))
            before_dead = before_alive is False or bool(before.get("eliminated"))
            after_dead = after.get("alive") is False or bool(after.get("eliminated"))
            if eliminated or before_dead:
                ignored += 1
                eliminated = True
                continue
            active.append(entry)
            if after_dead:
                eliminated = True
        entries.close()
        return active, ignored
    ordered = entries if compact_in_place and isinstance(entries, list) else sorted(
        entries, key=lambda e: (e.get("sequence_id", 0), e.get("step", 0))
    )
    if compact_in_place:
        ordered.sort(key=lambda e: (e.get("sequence_id", 0), e.get("step", 0)))
        active = ordered
        write_index = 0
    else:
        active = []
        write_index = -1
    eliminated = False
    ignored = 0
    for entry in ordered:
        if not isinstance(entry, dict):
            continue
        before, after = get_state(entry, "state_before"), get_state(entry, "state_after")
        context = (entry.get("payload") or {}).get("decision_context") or {}
        before_alive = before.get("alive", context.get("alive"))
        before_dead = before_alive is False or bool(before.get("eliminated"))
        after_dead = after.get("alive") is False or bool(after.get("eliminated"))
        if eliminated or before_dead:
            ignored += 1
            eliminated = True
            continue
        if compact_in_place:
            active[write_index] = entry
            write_index += 1
        else:
            active.append(entry)
        if after_dead:
            eliminated = True
    if compact_in_place:
        del active[write_index:]
    return active, ignored


def audit_json(path: Path, doc: dict, report: dict, loop_window: int, comp_window: int) -> None:
    player_id = doc.get("player_number")
    if player_id is None:
        raw_id = doc.get("player_id")
        player_id = raw_id + 1 if isinstance(raw_id, int) else path.stem
    player = f"Jogador {player_id}"
    report["players_seen"].add(str(player_id))
    entries_total = len(doc["entries"])
    report["entries_read"] += entries_total
    entries, ignored_after_elimination = _active_entries_before_elimination(
        doc["entries"], compact_in_place=True
    )
    doc["entries"] = entries
    report.setdefault("elimination_filter", {})[player] = {
        "entries_total": entries_total,
        "entries_analyzed_while_alive": len(entries),
        "entries_ignored_after_elimination": ignored_after_elimination,
        "active_action_count": sum(1 for entry in entries if isinstance(entry, dict) and entry.get("event_type") == "action"),
    }
    audit_purchase_sequences(entries, player, report)
    try:
        from viewer.purchase_unit_lifecycle_audit import audit_purchase_unit_lifecycle
    except ImportError:
        from purchase_unit_lifecycle_audit import audit_purchase_unit_lifecycle
    audit_purchase_unit_lifecycle(entries, player, report)
    try:
        from viewer.behavior_loop_audit import audit_behavior_loops
    except ImportError:
        from behavior_loop_audit import audit_behavior_loops
    audit_behavior_loops(entries, player, report, window=max(4, loop_window))
    audit_economic_actions(entries, player, report)
    audit_xp_stabilization_opportunities(entries, player, report)
    audit_composition_direction_changes(entries, player, report)
    audit_strategic_planner_diagnostics(entries, player, report)
    audit_board_quality(entries, player, report)
    audit_item_state(entries, player, report)
    audit_positioning_and_composition(entries, player, report)
    audit_team_progression(entries, player, report)
    timeline_start = len(report.setdefault("decision_timeline", []))
    outcomes_start = len(report.setdefault("round_outcome_timeline", []))
    audit_decision_context(entries, player, report)
    document_match_id = doc.get("match_id")
    # Stamp only records appended for this player without allocating temporary
    # slices proportional to the player's decision/outcome count.
    decision_timeline = report["decision_timeline"]
    for event_index in range(timeline_start, len(decision_timeline)):
        event = decision_timeline[event_index]
        event["source_file"] = path.name
        if document_match_id:
            event["match_id"] = document_match_id
    outcome_timeline = report["round_outcome_timeline"]
    for outcome_index in range(outcomes_start, len(outcome_timeline)):
        outcome = outcome_timeline[outcome_index]
        outcome["source_file"] = path.name
        if document_match_id:
            outcome["match_id"] = document_match_id
    if document_match_id:
        report.setdefault("session_metadata", {}).setdefault("match_id", document_match_id)
    report["log_files"].append(str(path))

    # The active-entry filter already sorted the list in place.
    recent_moves = deque(maxlen=loop_window)
    state_visits = defaultdict(lambda: deque(maxlen=loop_window))
    comp_history = deque(maxlen=comp_window)
    last_comp_key = None
    last_churn_episode_step = None

    for entry in entries:
        if not isinstance(entry, dict):
            continue
        event_type = str(entry.get("event_type", ""))
        step = entry.get("step")
        rnd = get_round(entry)
        payload = entry.get("payload") or {}
        before = get_state(entry, "state_before")
        after = get_state(entry, "state_after")
        if not after and event_type == "match_started":
            after = payload.get("state") or {}
        state = after or before

        if event_type == "action":
            action = payload.get("action") or []
            action_name = str(payload.get("action_name") or (
                ACTION_NAMES.get(action[0], "UNKNOWN") if action else "UNKNOWN"
            ))

            if action_name in ("MOVE_BENCH", "MOVE_BOARD") and before and after:
                sig = signature(after)
                previous = state_visits[sig]
                if previous:
                    try:
                        distance = int(step) - int(previous[-1]["step"])
                    except (TypeError, ValueError):
                        distance = 0
                    if 1 <= distance <= loop_window:
                        add_issue(report, "HIGH", "REPEATED_POSITION_AFTER_MOVE", player, rnd, step,
                                  f"Estado tabuleiro+banco repetido após movimento ({distance} passo(s)); possível loop.",
                                  {"previous_step": previous[-1]["step"], "signature": repr(sig)[:500]})
                state_visits[sig].append({"step": step, "round": rnd})

                old_pos, new_pos = positions(before), positions(after)
                moved = [(ident, old_pos.get(ident), new_pos.get(ident))
                         for ident in set(old_pos) | set(new_pos)
                         if old_pos.get(ident) != new_pos.get(ident)]
                recent_moves.append({"step": step, "round": rnd, "action": action_name,
                                     "moved": moved, "reward": payload.get("reward")})
                if len(recent_moves) >= 4:
                    tail = list(recent_moves)[-4:]
                    if all(len(item["moved"]) == 1 for item in tail):
                        ids = [item["moved"][0][0] for item in tail]
                        transitions = [(item["moved"][0][1], item["moved"][0][2]) for item in tail]
                        if (len(set(ids)) == 1 and transitions[0] == transitions[2]
                                and transitions[1] == transitions[3] and transitions[0] != transitions[1]):
                            add_issue(report, "CRITICAL", "UNIT_BACK_AND_FORTH", player, rnd, step,
                                      "A mesma unidade alternou entre duas posições em quatro movimentos consecutivos.",
                                      [{"step": x["step"], "transition": x["moved"][0][1:],
                                        "reward": x["reward"]} for x in tail])

            # Verifica fusão só com unidades já compradas: tabuleiro + banco.
            if after:
                counts = Counter()
                slots = defaultdict(list)
                for location, slot, unit in iter_units(after):
                    name = unit_name(unit).casefold()
                    star = int(unit.get("star", 1) or 1)
                    counts[(name, star)] += 1
                    slots[(name, star)].append(f"{location}[{slot}]")
                for (name, star), count in counts.items():
                    if star == 1 and count >= 3:
                        add_issue(report, "CRITICAL", "MISSING_ONE_TO_TWO_STAR_MERGE", player, rnd, step,
                                  f"{count} cópias 1★ de '{name}' no tabuleiro+banco após ação; fusão para 2★ aparentemente ausente.",
                                  {"copies": slots[(name, star)]})
                    elif star == 2 and count >= 3:
                        add_issue(report, "HIGH", "MISSING_TWO_TO_THREE_STAR_MERGE", player, rnd, step,
                                  f"{count} cópias 2★ de '{name}' no tabuleiro+banco; verifique fusão para 3★.",
                                  {"copies": slots[(name, star)]})

            # Diagnósticos da policy: sanidade numérica, não reconstitui máscaras.
            diagnostics = payload.get("policy_diagnostics")
            if not isinstance(diagnostics, (dict, list)) or not diagnostics:
                report["diagnostics_missing"] += 1
            elif isinstance(diagnostics, list):
                for item in diagnostics:
                    if not isinstance(item, dict):
                        continue
                    probs = item.get("probabilities")
                    if isinstance(probs, list) and probs:
                        numeric = [float(x) for x in probs if isinstance(x, (int, float))]
                        total = sum(numeric)
                        if numeric and abs(total - 1.0) > 0.03:
                            add_issue(report, "MEDIUM", "POLICY_PROBABILITY_SUM", player, rnd, step,
                                      f"Probabilidades somam {total:.4f}, esperado próximo de 1.",
                                      {"head": item.get("head"), "sum": total})
                    selected = item.get("selected_probability")
                    if isinstance(selected, (int, float)) and not 0 <= selected <= 1:
                        add_issue(report, "HIGH", "POLICY_SELECTED_PROBABILITY_RANGE", player, rnd, step,
                                  "selected_probability fora do intervalo [0, 1].", {"value": selected})

        if state and any(k in state for k in ("comp_direction", "strategy_name", "strategy_confidence")):
            comp = str(state.get("comp_direction") or "").strip()
            focus = str(state.get("comp_focus") or "").strip()
            strategy = str(state.get("strategy_name") or "").strip()
            confidence = state.get("strategy_confidence")
            scores = state.get("strategy_scores")
            core_units = state.get("core_units")
            if isinstance(confidence, (int, float)) and not 0 <= confidence <= 1:
                add_issue(report, "MEDIUM", "COMP_CONFIDENCE_RANGE", player, rnd, step,
                          "strategy_confidence fora de [0, 1].", {"value": confidence})
            if scores is not None and not isinstance(scores, dict):
                add_issue(report, "MEDIUM", "STRATEGY_SCORES_SHAPE", player, rnd, step,
                          "strategy_scores deveria ser objeto JSON.", {"type": type(scores).__name__})
            if core_units is not None and not isinstance(core_units, list):
                add_issue(report, "MEDIUM", "CORE_UNITS_SHAPE", player, rnd, step,
                          "core_units deveria ser lista.", {"type": type(core_units).__name__})
            if comp:
                comp_key = (comp, focus, strategy)
                if comp_key != last_comp_key:
                    comp_history.append({"step": step, "round": rnd, "comp": comp,
                                         "focus": focus, "strategy": strategy})
                    last_comp_key = comp_key
                    if len(comp_history) >= 4 and len({x["comp"] for x in comp_history}) >= 3:
                        if last_churn_episode_step is None or (isinstance(step, int) and isinstance(last_churn_episode_step, int) and step - last_churn_episode_step > comp_window):
                            add_issue(report, "MEDIUM", "COMP_DIRECTION_CHURN", player, rnd, step,
                                      "Episódio de mudanças repetidas de composição; revisar as transições listadas.",
                                      list(comp_history))
                            last_churn_episode_step = step
            if focus and isinstance(core_units, list) and core_units:
                if not any(focus.casefold() in str(unit).casefold()
                           or str(unit).casefold() in focus.casefold() for unit in core_units):
                    add_issue(report, "LOW", "FOCUS_NOT_IN_CORE_UNITS", player, rnd, step,
                              "comp_focus não aparece em core_units; confirmar se os campos deveriam coincidir.",
                              {"focus": focus, "core_units": core_units})

    if report["diagnostics_missing"] and not report["mask_note_added"]:
        report["notes"].append(
            "Os logs não persistem a máscara completa de ações válidas. Portanto, não é possível "
            "provar retrospectivamente se uma ação inválida foi bloqueada. Registre type_mask e "
            "máscaras condicionais por ação para validar mask de forma conclusiva."
        )
        report["mask_note_added"] = True


def audit_text(path: Path, report: dict, max_actions: int | None = None) -> None:
    """Extract every available event from legacy .tft text logs.

    These logs do not contain full per-action state snapshots. The timeline therefore
    preserves the source evidence and labels inferred conformity as a candidate.
    """
    try:
        from viewer.partitioned_artifacts import (
            DiskBackedJsonEntries, find_orphaned_partition_files,
            iter_partitioned_text_lines,
        )
        raw_position_warnings = Counter()
        raw_board_section = False
        for raw_line in iter_partitioned_text_lines(path):
            if "FIM DO ROUND" in raw_line:
                raw_board_section = False
            if "--- CONFIGURAÇÃO DO TABULEIRO ---" in raw_line:
                raw_board_section = True
            elif (
                "--- ITENS ---" in raw_line
                or "--- ESTADO DO BANCO ---" in raw_line
                or "🛒 LOJA:" in raw_line
                or "LOJA:" in raw_line
            ):
                raw_board_section = False
            elif raw_board_section and "⚠️" in raw_line:
                warning = raw_line.split("⚠️", 1)[1].strip().casefold()
                raw_position_warnings[warning] += 1
        log_lines = iter_partitioned_text_lines(path)
        orphaned_parts = find_orphaned_partition_files(path)
        if orphaned_parts:
            report.setdefault("notes", []).append(
                f"{path.name}: partes .tft órfãs de uma gravação interrompida: {orphaned_parts}"
            )
    except OSError as exc:
        print(f"[WARN] Falha lendo {path}: {exc}", file=sys.stderr)
        return
    match = re.search(r"player_(\d+)_log", path.name)
    player_id = match.group(1) if match else path.stem
    player = f"Jogador {player_id}"
    report["players_seen"].add(str(player_id))
    report["log_files"].append(str(path))

    action_line = re.compile(
        r"^\[(?P<time>[^]]+)\]\s*(?P<label>.*?)\s*\|\s*Rew:\s*(?P<reward>[+-]?\d+(?:\.\d+)?)",
        re.I,
    )
    round_line = re.compile(r"FIM DO ROUND\s+(?P<stage>\d+)-(?P<round>\d+)\s*\|\s*GOLD:\s*(?P<gold>\d+)", re.I)
    strategy_line = re.compile(r"STRATEGY:\s*(?P<strategy>[^|]+)\|\s*COMP DIRECTION:\s*(?P<direction>[^|]+)\|\s*FOCUS:\s*(?P<focus>[^|]+)", re.I)
    reason_line = re.compile(r"STRATEGY REASON:\s*(?P<reason>.*?)\s*\|\s*CONF:\s*(?P<confidence>[+-]?\d+(?:\.\d+)?)", re.I)
    gold_line = re.compile(r"GOLD:\s*(?P<gold>\d+)\s*\|\s*renda base\s*\+(?P<base>\d+)\s*\|\s*juros\s*\+(?P<interest>\d+)\s*\|\s*sequência\s*\+(?P<streak>\d+)\s*\|\s*vitória\s*\+(?P<win>\d+)", re.I)
    comp_line = re.compile(r"COMP BEFORE -> AFTER:\s*dir=(?P<before>.*?)\s*->\s*(?P<after>.*?)\s*\|\s*foco=(?P<focus_before>.*?)\s*->\s*(?P<focus_after>.*?)\s*\|\s*lock=(?P<lock_before>.*?)\s*->\s*(?P<lock_after>.*?)\s*\|\s*strength=(?P<strength_before>[\d.]+)\s*->\s*(?P<strength_after>[\d.]+)", re.I)
    fit_line = re.compile(r"FIT UNIDADE:\s*(?P<unit>.*?)\s*\|\s*core=(?P<core>.*?)\s*\|\s*fit=(?P<fit>-?[\d.]+)\s*\|\s*(?P<traits>.*)", re.I)
    income_line = re.compile(r"RENDA PRÓXIMO ROUND:\s*\+(?P<base>\d+) base,\s*\+(?P<interest>\d+) juros,\s*\+(?P<streak>\d+) sequência,\s*\+(?P<win>\d+) vitória \(total:\s*\+(?P<total>\d+)\)", re.I)
    direction_line = re.compile(r"COMP DIRECTION:\s*(?P<direction>[^|]+)\|\s*FOCUS:\s*(?P<focus>[^|]+)\|\s*LOCK:\s*(?P<lock>[^|]+)\|\s*STRENGTH:\s*(?P<strength>[\d.]+)", re.I)
    metrics = {
        "player": player, "actions": 0, "action_counts": {}, "reward_by_action": {},
        "strategy_action_counts": {},
        "gold_observations": DiskBackedJsonEntries(),
        "rounds": DiskBackedJsonEntries(),
        "composition_changes": 0,
        "composition_change_events": DiskBackedJsonEntries(),
        "position_warnings": Counter(), "position_warnings_raw": raw_position_warnings,
        "position_warning_classifications": Counter(),
        "active_action_limit": max_actions,
        "item_snapshots": 0, "item_nonempty_snapshots": 0,
        "shop_snapshots": 0, "shop_offers": 0, "buy_costs": 0,
        "strategies_seen": Counter(), "reward_sum": 0.0,
        "timeline": DiskBackedJsonEntries(),
    }
    current_round = "?"
    current_event = None
    board_section = False
    board_snapshot_sequence = 0
    seen_position_warnings_in_scope: set[tuple] = set()
    item_section = False
    shop_section = False
    for line_no, line in enumerate(log_lines, 1):
        if max_actions is not None and metrics["actions"] >= max_actions and action_line.search(line):
            break
        rm = round_line.search(line)
        if rm:
            current_round = f"{rm.group('stage')}-{rm.group('round')}"
            metrics["rounds"].append({"round": current_round, "gold": int(rm.group("gold")), "line": line_no})
            # Round-summary metadata describes a boundary snapshot, not the previous action.
            current_event = None
            board_section = item_section = shop_section = False
        if "--- CONFIGURAÇÃO DO TABULEIRO ---" in line:
            board_snapshot_sequence += 1
            board_section, item_section, shop_section = True, False, False
        elif "--- ITENS ---" in line:
            board_section, item_section, shop_section = False, True, False
            metrics["item_snapshots"] += 1
        elif "--- ESTADO DO BANCO ---" in line:
            board_section, item_section, shop_section = False, False, False
        elif "🛒 LOJA:" in line or "LOJA:" in line:
            board_section, item_section, shop_section = False, False, True
            metrics["shop_snapshots"] += 1
            metrics["shop_offers"] += max(0, line.count(",") + 1)
        elif board_section and "⚠️" in line:
            warning = line.split("⚠️", 1)[1].strip().casefold()
            active_action = current_event is not None
            scope = (
                ("action", current_event["line"])
                if active_action else ("board_snapshot", board_snapshot_sequence)
            )
            warning_key = (scope, warning)
            duplicate_in_scope = warning_key in seen_position_warnings_in_scope
            seen_position_warnings_in_scope.add(warning_key)
            classification = (
                "repeated_in_same_action_window" if active_action and duplicate_in_scope
                else "active_action_window" if active_action
                else "repeated_outside_action_window" if duplicate_in_scope
                else "outside_active_action_window"
            )
            metrics["position_warnings"][warning] += int(active_action)
            metrics["position_warning_classifications"][classification] += 1
            warning_evidence = {
                "warning": warning,
                "classification": classification,
                "active_action_window": active_action,
                "duplicate_in_scope": duplicate_in_scope,
                "board_snapshot_sequence": board_snapshot_sequence,
                "action_line": current_event.get("line") if active_action else None,
                "action": current_event.get("action") if active_action else None,
                "action_reward": current_event.get("reward") if active_action else None,
                "line": line_no,
            }
            if active_action:
                current_event.setdefault("position_warnings", []).append(warning_evidence)
            add_issue(report, "LOW", "TEXT_POSITION_WARNING", player, current_round, line_no,
                      f"Warning de posicionamento emitido pelo Viewer: {warning}.",
                      {"line": line.strip(), "source": str(path), **warning_evidence})
        if item_section and any(token in line.casefold() for token in ("componentes:", "itens na bag:", "itens equipados:")):
            if not re.search(r":\s*nenhum\s*$", line.strip(), re.I):
                metrics["item_nonempty_snapshots"] += 1

        am = action_line.search(line)
        if am:
            label = am.group("label").strip()
            reward = float(am.group("reward"))
            upper = label.upper()
            if upper.startswith("COMPROU:"):
                action = "BUY"
                cost_match = re.search(r"Custo\s+(\d+)", label, re.I)
                cost = int(cost_match.group(1)) if cost_match else None
                metrics["buy_costs"] += cost or 0
            elif upper.startswith("VENDEU:"):
                action = "SELL"
                cost = None
            elif upper.startswith("MOVE BENCH"):
                action, cost = "MOVE_BENCH", None
            elif upper.startswith("MOVE BOARD"):
                action, cost = "MOVE_BOARD", None
            elif "PASSOU TURNO" in upper:
                action, cost = "PASS", None
            elif "XP" in upper and any(word in upper for word in ("COMPROU", "BUY", "EXPERIÊNCIA")):
                action, cost = "BUY_XP", None
            elif "REROLL" in upper or "RE-ROLL" in upper or "RE-ROL" in upper:
                action, cost = "REROLL", None
            elif "ITEM" in upper or "BIGORNA" in upper or "COMPONENTE" in upper:
                action, cost = "ITEM", None
            else:
                action, cost = "OTHER", None
            current_event = {
                "player": player, "line": line_no, "timestamp": am.group("time"),
                "round": current_round, "action": action, "raw_action": label,
                "reward": reward, "cost": cost, "strategy": None, "strategy_reason": None,
                "confidence": None, "comp_direction": None, "comp_focus": None,
                "gold_after": None, "income": None, "unit_fit": None,
                "composition_transition": None, "source": str(path),
            }
            metrics["timeline"].append(current_event)
            metrics["actions"] += 1
            metrics["action_counts"][action] = metrics["action_counts"].get(action, 0) + 1
            bucket = metrics["reward_by_action"].setdefault(action, {"count": 0, "sum": 0.0, "positive": 0, "negative": 0})
            bucket["count"] += 1
            bucket["sum"] += reward
            bucket["positive"] += int(reward > 0)
            bucket["negative"] += int(reward < 0)
            metrics["reward_sum"] += reward
            # Keep board_section open across the action line: warnings emitted
            # immediately after the action still belong to this active action window.
            item_section = shop_section = False
            continue

        if current_event is None:
            continue
        sm = strategy_line.search(line)
        if sm:
            current_event["strategy"] = sm.group("strategy").strip()
            current_event["comp_direction"] = sm.group("direction").strip()
            current_event["comp_focus"] = sm.group("focus").strip()
            strategy = current_event["strategy"]
            metrics["strategies_seen"][strategy] += 1
            key = f"{strategy}::{current_event['action']}"
            metrics["strategy_action_counts"][key] = metrics["strategy_action_counts"].get(key, 0) + 1
            dm = direction_line.search(line)
            if dm:
                current_event["composition_locked"] = dm.group("lock").strip()
                current_event["composition_strength"] = float(dm.group("strength"))
        rm2 = reason_line.search(line)
        if rm2:
            current_event["strategy_reason"] = rm2.group("reason").strip()
            current_event["confidence"] = float(rm2.group("confidence"))
        gm = gold_line.search(line)
        if gm:
            observation = {
                "gold": int(gm.group("gold")), "base_income": int(gm.group("base")),
                "interest": int(gm.group("interest")), "streak_income": int(gm.group("streak")),
                "win_income": int(gm.group("win")), "round": current_round, "line": line_no,
            }
            current_event["gold_after"] = observation["gold"]
            current_event["income"] = observation
            metrics["gold_observations"].append(observation)
        cm = comp_line.search(line)
        if cm:
            transition = {key: value.strip() for key, value in cm.groupdict().items()}
            current_event["composition_transition"] = transition
            if transition["before"] != transition["after"] or transition["focus_before"] != transition["focus_after"]:
                metrics["composition_changes"] += 1
                metrics["composition_change_events"].append({"line": line_no, "round": current_round, **transition})
        fm = fit_line.search(line)
        if fm:
            current_event["unit_fit"] = {
                "unit": fm.group("unit").strip(), "core": fm.group("core").strip().casefold() in ("sim", "yes", "true"),
                "fit": float(fm.group("fit")), "traits": fm.group("traits").strip(),
            }
        im = income_line.search(line)
        if im:
            current_event["next_round_income"] = {key: int(value) for key, value in im.groupdict().items()}
        if current_event["strategy"] == "FAST8" and current_event["action"] == "REROLL":
            current_event["conformity_candidate"] = "FAST8_REROLL_REVIEW"
        elif current_event["strategy"] == "SLOWROLL" and current_event["action"] == "BUY_XP":
            current_event["conformity_candidate"] = "SLOWROLL_BUY_XP_REVIEW"
        metrics["timeline"].replace(-1, current_event)

    for action_index, action in enumerate(metrics["timeline"]):
        if action["strategy"] == "STABILIZE" and action["action"] == "PASS" and action.get("gold_after") is not None and action["gold_after"] >= 10:
            action["conformity_candidate"] = "STABILIZE_PASS_WITH_GOLD_REVIEW"
        # Unit purchases are a valid ECON use of gold below 50: they can
        # complete pairs/upgrades or preserve a useful shop opportunity.
        # Only non-unit spending remains a review candidate, and it is not
        # automatically a violation because XP/reroll value is contextual.
        if (action["strategy"] == "ECON"
                and action["action"] in ("BUY_XP", "REROLL")
                and action.get("gold_after") is not None
                and action["gold_after"] < 50):
            action["conformity_candidate"] = "ECON_NON_UNIT_SPEND_BELOW_50_REVIEW"
        if action.get("conformity_candidate"):
            add_issue(report, "MEDIUM", action["conformity_candidate"], player, action.get("round"),
                      action.get("line"), "Possível divergência entre estratégia observada e ação; revisar HP, nível, valor marginal e alternativas que não estão totalmente disponíveis no log legado.",
                      {k: action.get(k) for k in ("action", "strategy", "strategy_reason", "gold_after", "comp_direction", "comp_focus", "reward", "raw_action")})
        metrics["timeline"].replace(action_index, action)
    for action, bucket in metrics["reward_by_action"].items():
        bucket["mean"] = round(bucket["sum"] / bucket["count"], 5) if bucket["count"] else 0.0
    metrics["mean_reward"] = round(
        metrics["reward_sum"] / metrics["actions"], 5
    ) if metrics["actions"] else 0.0
    metrics.pop("reward_sum", None)
    metrics["strategies_seen"] = dict(metrics["strategies_seen"])
    metrics["position_warnings"] = dict(metrics["position_warnings"])
    metrics["position_warnings_raw"] = dict(metrics["position_warnings_raw"])
    metrics["position_warning_classifications"] = dict(metrics["position_warning_classifications"])
    metrics["position_warning_occurrences_raw"] = sum(metrics["position_warnings_raw"].values())
    metrics["position_warning_occurrences_active"] = sum(metrics["position_warnings"].values())
    classified_warning_count = sum(metrics["position_warning_classifications"].values())
    metrics["position_warning_occurrences_outside_active_window"] = (
        metrics["position_warning_classifications"].get("outside_active_action_window", 0)
        + metrics["position_warning_classifications"].get("repeated_outside_action_window", 0)
    )
    metrics["position_warning_occurrences_unprocessed"] = max(
        0, metrics["position_warning_occurrences_raw"] - classified_warning_count
    )
    metrics["position_warning_occurrences_duplicate"] = (
        metrics["position_warning_classifications"].get("repeated_in_same_action_window", 0)
        + metrics["position_warning_classifications"].get("repeated_outside_action_window", 0)
    )
    report.setdefault("decision_timeline", []).extend(metrics["timeline"])
    # Corroborate movement oscillations with a fixed-size sliding window.
    # Text labels are not unit identity; these remain review candidates.
    moves = deque(maxlen=4)
    for event in metrics["timeline"]:
        if event["action"] not in ("MOVE_BENCH", "MOVE_BOARD"):
            continue
        mm = MOVE_RE.search(event["raw_action"] + " | Rew: " + str(event["reward"]))
        if not mm:
            continue
        moves.append((
            event["line"], event["round"], mm.group(1), mm.group(2).strip(),
            mm.group(3).strip(), event["reward"], event["raw_action"],
        ))
        if len(moves) == 4:
            a, b, c, d = moves
            if (a[2:5] == c[2:5] and b[2:5] == d[2:5] and a[2:5] != b[2:5]):
                add_issue(report, "HIGH", "TEXT_MOVE_OSCILLATION", player, d[1], d[0],
                          "Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados.",
                          [a[6], b[6], c[6], d[6]])
    # Keep the per-player timeline available to direct audit_text callers.
    # audit_session_inputs moves it into the aggregate text timeline and then
    # releases this per-player store to avoid duplicate persisted payloads.
    report.setdefault("text_log_metrics", {})[player] = metrics


def _resolve_policy_input_dimensions_from_checkpoint(metadata: dict) -> dict:
    """Recover legacy session dimensions only from the exact SHA-256-bound checkpoint."""
    if isinstance(metadata.get("policy_input_dimensions"), dict):
        return {}
    raw_checkpoint_path = str(metadata.get("checkpoint_path") or "").replace("\\", "/")
    checkpoint_path = Path(raw_checkpoint_path).expanduser()
    expected_sha = metadata.get("checkpoint_sha256")
    checkpoint_name = raw_checkpoint_path.rsplit("/", 1)[-1]
    if not checkpoint_path.is_file() and checkpoint_name:
        # A cloned repository may move while the session keeps the old absolute path.
        # Resolve only by basename here; the exact SHA-256 below remains mandatory.
        local_candidate = REPO_ROOT / checkpoint_name
        if local_candidate.is_file():
            checkpoint_path = local_candidate
    if not checkpoint_path.is_file() or not isinstance(expected_sha, str) or len(expected_sha) != 64:
        return {"policy_input_dimensions_error": "checkpoint_path_or_sha256_unavailable"}

    digest = hashlib.sha256()
    try:
        with checkpoint_path.open("rb") as source:
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError:
        return {"policy_input_dimensions_error": "checkpoint_file_unreadable"}
    if digest.hexdigest() != expected_sha:
        return {"policy_input_dimensions_error": "checkpoint_sha256_mismatch"}

    try:
        import torch
        from semantic_observation import build_policy_input_dimension_contract
        try:
            payload = torch.load(
                checkpoint_path, map_location="cpu", weights_only=False, mmap=True
            )
        except TypeError:
            payload = torch.load(
                checkpoint_path, map_location="cpu", weights_only=False
            )
    except Exception as exc:
        return {"policy_input_dimensions_error": f"checkpoint_metadata_load_failed:{type(exc).__name__}"}

    run_manifest = payload.get("training_run_manifest") if isinstance(payload, dict) else None
    policy_identity = run_manifest.get("policy") if isinstance(run_manifest, dict) else None
    carrier_dim = policy_identity.get("observation_carrier_dim") if isinstance(policy_identity, dict) else None
    session_dim = metadata.get("observation_dim")
    if type(carrier_dim) is not int:
        return {"policy_input_dimensions_error": "checkpoint_carrier_dimension_missing"}
    if type(session_dim) is not int:
        return {"policy_input_dimensions_error": "session_observation_dimension_missing"}
    if carrier_dim != session_dim:
        return {
            "checkpoint_observation_carrier_dim": carrier_dim,
            "policy_input_dimensions_error": "checkpoint_session_carrier_dimension_mismatch",
        }

    policy_state = payload.get("policy")
    encoder_weight = (
        policy_state.get("semantic_encoder.0.weight")
        if isinstance(policy_state, dict) else None
    )
    semantic_contract = payload.get("semantic_state_contract")
    if not isinstance(encoder_weight, torch.Tensor) or encoder_weight.ndim != 2:
        return {"policy_input_dimensions_error": "checkpoint_semantic_encoder_shape_missing"}
    encoder_dim = int(encoder_weight.shape[1])
    declared_encoder_dim = policy_identity.get("semantic_encoder_input_dim") if isinstance(policy_identity, dict) else None
    if declared_encoder_dim is not None and declared_encoder_dim != encoder_dim:
        return {"policy_input_dimensions_error": "checkpoint_semantic_encoder_dimension_mismatch"}
    try:
        dimensions = build_policy_input_dimension_contract(
            carrier_dim, semantic_contract, encoder_dim
        )
    except (TypeError, ValueError):
        return {"policy_input_dimensions_error": "checkpoint_semantic_contract_invalid"}
    declared_dimensions = policy_identity.get("input_dimensions") if isinstance(policy_identity, dict) else None
    if declared_dimensions is not None and declared_dimensions != dimensions:
        return {"policy_input_dimensions_error": "checkpoint_declared_input_dimensions_mismatch"}
    return {
        "observation_carrier_dim": session_dim,
        "checkpoint_observation_carrier_dim": carrier_dim,
        "observation_carrier_dimension_status": "matched",
        "policy_input_dimensions_verified": True,
        "policy_input_dimensions": dimensions,
        "policy_input_dimensions_source": "checkpoint_file_sha256_verified",
    }


def markdown_report(report: dict) -> str:
    counts = Counter(x["severity"] for x in report["issues"])
    lines = [
        "# Auditoria da partida TFT", "",
        f"- Arquivos lidos: **{len(set(report['log_files']))}**",
        f"- Jogadores encontrados: **{len(report['players_seen'])}** ({', '.join(report['players_seen']) or 'nenhum'})",
        f"- Registros estruturados analisados: **{report['entries_read']}**",
        f"- Achados: **{len(report['issues'])}**",
        f"- CRITICAL: {counts['CRITICAL']} | HIGH: {counts['HIGH']} | MEDIUM: {counts['MEDIUM']} | LOW: {counts['LOW']}", "",
    ]
    if report.get("text_log_metrics"):
        raw_warnings = sum(
            metrics.get("position_warning_occurrences_raw", 0)
            for metrics in report["text_log_metrics"].values()
        )
        active_warnings = sum(
            metrics.get("position_warning_occurrences_active", 0)
            for metrics in report["text_log_metrics"].values()
        )
        lines += [
            "### Reconciliação dos avisos de posicionamento",
            "",
            f"- Avisos nos logs completos: **{raw_warnings}**",
            f"- Avisos dentro do trecho de ações ativas auditado: **{active_warnings}**",
            f"- Avisos fora do limite de ações ativas: **{max(0, raw_warnings - active_warnings)}**",
            "",
            "Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.",
            "",
        ]
    positioning_by_player = report.get("positioning_audit_metrics") or {}
    if positioning_by_player:
        lines += [
            "### Geometria e proteção de posicionamento",
            "",
            "| Jogador | Snapshots | Orientação validada | Orientação inconclusiva | Revisões estruturais | Proteção de carry | Ameaçados | Sem ameaça no mapa | Ameaça inconclusiva |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for player, metrics in sorted(positioning_by_player.items()):
            lines.append(
                f"| {player} | {metrics.get('snapshots_with_board', 0)} | "
                f"{metrics.get('orientation_verified_snapshots', 0)} | "
                f"{metrics.get('orientation_inconclusive_snapshots', 0)} | "
                f"{metrics.get('structural_review_alerts', 0)} | "
                f"{metrics.get('carry_protection_review_alerts', 0)} | "
                f"{metrics.get('tactical_threatened_units', 0)} | "
                f"{metrics.get('tactical_clear_units', 0)} | "
                f"{metrics.get('tactical_inconclusive_units', 0)} |"
            )
        lines += [
            "",
            "As revisões de carry usam apenas vizinhança local de unidades aliadas. Sem alcance e ameaças inimigas no snapshot, a conclusão tática permanece inconclusiva.",
            "",
        ]
    metadata = report.get("session_metadata") or {}
    if metadata:
        lines += [
            "## Metadados da sessão",
            "",
            f"- Match ID: {metadata.get('match_id', '—')}",
            f"- Seed: {metadata.get('seed', '—')} | Engine: {metadata.get('engine', '—')} | Política determinística: {metadata.get('deterministic', '—')}",
            f"- Checkpoint SHA-256: {metadata.get('checkpoint_sha256', '—')}",
            f"- Policy: {metadata.get('policy_class', '—')} | Action dims: {metadata.get('action_dims', '—')}",
        ]
        dimensions = metadata.get("policy_input_dimensions")
        if isinstance(dimensions, dict):
            carrier = dimensions.get("observation_carrier") or {}
            semantic = dimensions.get("semantic_state") or {}
            numeric = semantic.get("numeric") or {}
            champions = semantic.get("champion_ids") or {}
            traits = semantic.get("trait_ids") or {}
            item_blocks = semantic.get("item_blocks") or {}
            encoder = dimensions.get("policy_encoder") or {}
            lines += [
                f"- Observation carrier: {carrier.get('shape', 'não registrado')} "
                f"(dimensão {carrier.get('dimension', 'não registrada')}; papel: {carrier.get('role', 'não identificado')})",
                f"- Carrier no Engine: {metadata.get('observation_carrier_shape', 'não registrado')} | "
                f"Carrier esperado pelo checkpoint: {metadata.get('checkpoint_observation_carrier_dim', 'não registrado')} "
                f"(validação: {metadata.get('observation_carrier_dimension_status', 'não registrada')})",
                f"- Semantic state: {semantic.get('contract_id', 'não registrado')} v{semantic.get('contract_version', '—')} | "
                f"numeric {numeric.get('shape', 'não registrado')} | champion_ids {champions.get('shape', 'não registrado')} | "
                f"trait_ids {traits.get('shape', 'não registrado')}",
                f"- Semantic item blocks: {item_blocks or 'não registrados'}",
                f"- Entrada do semantic encoder: {encoder.get('semantic_encoder_input_dim', 'não registrada')} | "
                f"Dimensões verificadas: {metadata.get('policy_input_dimensions_verified', False)} | "
                f"Origem da validação: {metadata.get('policy_input_dimensions_source', 'não registrada')}",
            ]
        else:
            lines.append(
                f"- Dimensões PPO: não registradas no contrato explícito. "
                f"Campo legado observation_dim={metadata.get('observation_dim', 'ausente')} "
                "não é interpretado como dimensão total de features. "
                f"Validação do checkpoint: {metadata.get('policy_input_dimensions_error', 'não executada ou indisponível')}."
            )
        lines += [
            f"- Sidecars estruturados descobertos: {report.get('input_inventory', {}).get('structured_sidecars_discovered', 0)}",
            "",
        ]
    if report.get("elimination_filter"):
        ignored = sum(int(value.get("entries_ignored_after_elimination", 0))
                      for value in report["elimination_filter"].values())
        active = sum(int(value.get("entries_analyzed_while_alive", 0))
                     for value in report["elimination_filter"].values())
        lines += [f"- Decisões analisadas enquanto os jogadores estavam vivos: **{active}**",
                  f"- Entradas posteriores à eliminação ignoradas: **{ignored}**",
                  "- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.", ""]
    focus_players = ("Jogador 4", "Jogador 6", "Jogador 7")
    if any(
        player in report.get(bucket, {})
        for bucket in ("team_progression_metrics", "xp_stabilization_metrics",
                       "purchase_sequence_metrics", "item_state_metrics")
        for player in focus_players
    ):
        lines += ["## Revisão prioritária — jogadores 4, 6 e 7", "",
                  "| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player in focus_players:
            team = report.get("team_progression_metrics", {}).get(player, {})
            xp = report.get("xp_stabilization_metrics", {}).get(player, {})
            sales = report.get("purchase_sequence_metrics", {}).get(player, {})
            items = report.get("item_state_metrics", {}).get(player, {})
            useful_classes = {
                "IMMEDIATE_UPGRADE", "PAIR_POTENTIAL", "SYNERGY_MILESTONE",
                "BOARD_STRENGTH_GAIN", "COMPOSITION_COMPATIBILITY", "BENCH_POTENTIAL_ONLY",
            }
            useful_buys = sum(
                1 for record in team.get("purchase_records", [])
                if record.get("classification") in useful_classes
            )
            lines.append(
                f"| {player} | {team.get('final_gold', '—')} | {team.get('final_level', '—')} | "
                f"{xp.get('xp_purchases', '—')} | {xp.get('review_window_count', '—')} | "
                f"{useful_buys if 'purchase_records' in team else '—'} | "
                f"{sales.get('sales_requiring_review', '—')} | "
                f"{sales.get('sales_with_demonstrated_compensation', '—')} | "
                f"{'sim' if items.get('component_conversion_review') else 'não/inconclusivo'} | "
                f"{items.get('anvil_choices', '—')} |"
            )
        lines += ["", "A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.", ""]

    if report.get("text_log_metrics"):
        lines += ["## Reconstrução de decisões dos logs legados", "",
                  "Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.", "",
                  "| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player, metrics in sorted(report["text_log_metrics"].items()):
            counts = metrics.get("action_counts", {})
            lines.append(
                f"| {player} | {metrics.get('actions', 0)} | {counts.get('BUY', 0)} | {counts.get('SELL', 0)} | "
                f"{counts.get('BUY_XP', 0)} | {counts.get('REROLL', 0)} | {counts.get('PASS', 0)} | "
                f"{counts.get('MOVE_BENCH', 0) + counts.get('MOVE_BOARD', 0)} | {metrics.get('mean_reward', 0):.4f} | "
                f"{metrics.get('composition_changes', 0)} | {metrics.get('position_warning_occurrences_active', sum(metrics.get('position_warnings', {}).values()))}/{metrics.get('position_warning_occurrences_raw', sum(metrics.get('position_warnings', {}).values()))} |"
            )
            lines.append(f"- {player} — ações por estratégia: " + ", ".join(f"{k}: {v}" for k, v in sorted(metrics.get("strategy_action_counts", {}).items())))
            warning_classes = metrics.get("position_warning_classifications", {})
            lines.append(
                f"- {player} — warnings de posicionamento: ativos={metrics.get('position_warning_occurrences_active', 0)}, "
                f"fora da janela={metrics.get('position_warning_occurrences_outside_active_window', 0)}, "
                f"repetidos={metrics.get('position_warning_occurrences_duplicate', 0)}, "
                f"não processados pelo limite={metrics.get('position_warning_occurrences_unprocessed', 0)} "
                f"({', '.join(f'{name}: {count}' for name, count in sorted(warning_classes.items())) or 'sem classificação'})."
            )
            lines.append(f"- {player} — recompensas por ação: " + ", ".join(f"{k}: média {v.get('mean', 0):.4f} (n={v.get('count', 0)})" for k, v in sorted(metrics.get("reward_by_action", {}).items())))
        lines += ["", "### Timeline por decisão", "",
                  "| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |",
                  "|---|---|---|---|---|---|---:|---:|---|---|---:|---|"]
        for event in report.get("text_decision_timeline", report.get("decision_timeline", [])):
            income = event.get("income") or {}
            note = event.get("conformity_candidate", "")
            safe = lambda value: str(value if value is not None else "—").replace("|", "\\|").replace("\n", " ")
            lines.append(
                f"| {safe(event.get('player'))} | {safe(event.get('round'))} | {safe(event.get('timestamp'))} | "
                f"{safe(event.get('raw_action'))} | {safe(event.get('strategy'))} | {safe(event.get('strategy_reason'))} | "
                f"{safe(event.get('gold_after'))} | {safe(income.get('interest'))} | {safe(event.get('comp_direction'))} | "
                f"{safe(event.get('comp_focus'))} | {float(event.get('reward') or 0):.4f} | {safe(note)} |"
            )
        lines += ["", "As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.", ""]

    if report.get("text_log_metrics"):
        lines += [
            "### Evidência adicional dos logs do Viewer",
            "",
            "| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for player, metrics in sorted(report["text_log_metrics"].items()):
            lines.append(
                f"| {player} | {len(metrics.get('rounds', []))} | {metrics.get('shop_snapshots', 0)} | "
                f"{metrics.get('shop_offers', 0)} | {metrics.get('item_snapshots', 0)} | "
                f"{metrics.get('item_nonempty_snapshots', 0)} | {len(metrics.get('gold_observations', []))} | "
                f"{metrics.get('composition_changes', 0)} | {metrics.get('position_warning_occurrences_active', sum(metrics.get('position_warnings', {}).values()))}/{metrics.get('position_warning_occurrences_raw', sum(metrics.get('position_warnings', {}).values()))} |"
            )
        lines += [
            "",
            "Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.",
            "",
        ]

    if report.get("decision_audit_metrics"):
        lines += ["## Auditoria decisão por decisão", "",
                  "| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player, m in sorted(report["decision_audit_metrics"].items()):
            lines.append(f"| {player} | {m['actions']} | {m['mask_snapshots']} | {m['chosen_type_enabled']} | {m['chosen_type_disabled']} | {m['full_action_validation_available']} | {m['full_action_validation_failed']} | {m['decision_state_complete']} | {m['reward_channels_complete']} | {m['unit_identity_observations']} | {m['unit_additions']}/{m['unit_removals']} |")
        lines += ["", "### Timeline", "",
                  "| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |",
                  "|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|"]
        cell = lambda v: str(v if v is not None else "—").replace("|", "\\|").replace("\n", " ")
        for d in report.get("decision_timeline", []):
            c, r, m, u = d.get("decision_context") or {}, d.get("reward_components") or {}, d.get("legal_action_audit") or {}, d.get("unit_changes") or {}
            added = ",".join(str(x.get("uuid")) for x in u.get("added", [])) or "—"
            removed = ",".join(str(x.get("uuid")) for x in u.get("removed", [])) or "—"
            legal = ", ".join(x.get("name", str(x.get("id"))) for x in m.get("legal_action_types", []))
            lines.append(f"| {cell(d.get('player'))} | {cell(d.get('round'))} | {cell(d.get('step'))} | {cell(d.get('action_name'))} | {cell(d.get('strategy'))} | {cell(c.get('hp'))} | {cell(c.get('level'))} | {cell(c.get('gold'))} | {cell(c.get('interest_if_resolved_now'))} | {cell(c.get('board_power'))} | {cell(str(c.get('composition_direction') or '—') + '/' + str(c.get('composition_focus') or '—'))} | {cell(legal)} | {cell(m.get('chosen_type_enabled'))} | {cell(m.get('chosen_action_fully_validated'))} | {cell(r.get('action'))} | {cell(r.get('combat'))} | {cell(r.get('placement'))} | +{cell(added)} / -{cell(removed)} |")
        lines += ["", "Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.", ""]

    if report.get("economic_action_metrics"):
        lines += ["## Auditoria econômica por ação", "",
                  "| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |",
                   "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player, metrics in sorted(report["economic_action_metrics"].items()):
            lines.append(
                f"| {player} | {metrics['actions']} | {metrics['gold_spent']} | {metrics['gold_recovered']} | "
                f"{metrics['potential_interest_lost']} | {metrics['xp_without_level_up']} | {metrics['xp_level_up_unused']} | "
                f"{metrics['rerolls_without_immediate_gain']} | {metrics['rerolls_followed_by_pass']} | "
                f"{metrics.get('final_gold', '—')} | {metrics.get('final_board_power', '—')} |"
            )
            action_breakdown = ", ".join(
                f"{name}: {values['gold_spent']}g"
                for name, values in sorted(metrics.get("by_action", {}).items())
            ) or "nenhum"
            stage_breakdown = ", ".join(
                f"stage {stage}: {values['gold_spent']}g"
                for stage, values in sorted(metrics.get("by_stage", {}).items())
            ) or "nenhum"
            lines.append(f"- {player} — gasto por ação: {action_breakdown}")
            lines.append(f"- {player} — gasto por estágio: {stage_breakdown}")
        lines += ["", "Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.", ""]
    if report.get("xp_stabilization_metrics"):
        lines += ["### Janelas de XP e estabilização para revisão", "",
                  "| Jogador | Compras de XP | Janelas de revisão |", "|---|---:|---:|"]
        for player, metrics in sorted(report["xp_stabilization_metrics"].items()):
            lines.append(f"| {player} | {metrics['xp_purchases']} | {metrics['review_window_count']} |")
            for window in metrics.get("review_windows", []):
                lines.append(
                    f"- {player} · {window['round']} · step {window['step']}: {window['action']} "
                    f"com {window['gold_before']}g, HP {window.get('hp_before') or '—'}, "
                    f"nível {window['level_before']}/{window['target_level']} ({window['strategy']})."
                )
        lines += ["", "Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.", ""]

    if report.get("composition_direction_metrics"):
        lines += ["## Auditoria de mudanças de composição", "",
                  "| Jogador | Mudanças | Com ganho mensurável | Sem ganho mensurável | Taxa sem ganho |",
                  "|---|---:|---:|---:|---:|"]
        for player, metrics in sorted(report["composition_direction_metrics"].items()):
            lines.append(
                f"| {player} | {metrics['direction_changes']} | "
                f"{metrics['changes_with_measurable_gain']} | "
                f"{metrics['changes_without_measurable_gain']} | "
                f"{metrics.get('rate_without_measurable_gain', 0.0):.1%} |"
            )
        lines += ["", "Os detalhes por transição permanecem nos dados estruturados de origem. "
                  "‘Sem ganho mensurável’ indica falta de evidência nos campos disponíveis, não prova de decisão ruim.", ""]

    if report.get("board_quality_metrics"):
        lines += ["## Qualidade estrutural e posicionamento do tabuleiro", "",
                  "| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player, metrics in sorted(report["board_quality_metrics"].items()):
            structural_delta = metrics.get("mean_structural_delta")
            structural_score = metrics.get("mean_structural_score")
            positional_score = metrics.get("mean_positional_score")
            structural_text = f"{structural_delta:.4f}" if structural_delta is not None else "—"
            structural_score_text = f"{structural_score:.4f}" if structural_score is not None else "—"
            positional_score_text = f"{positional_score:.4f}" if positional_score is not None else "—"
            positional_delta = metrics.get("mean_positional_delta")
            positional_delta_text = f"{positional_delta:.4f}" if positional_delta is not None else "—"
            lines.append(
                f"| {player} | {metrics['actions_with_metrics']} | "
                f"{metrics['positive_quality_delta']} | {metrics['negative_quality_delta']} | "
                f"{metrics['neutral_quality_delta']} | {metrics['mean_quality_delta']:.4f} | "
                f"{structural_score_text} | {structural_text} | {positional_score_text} | {positional_delta_text} | "
                f"{metrics['mean_quality_delta_when_combat_reward_positive']:.4f} | "
                f"{metrics['mean_quality_delta_when_combat_reward_negative']:.4f} |"
            )
            breakdown = ", ".join(
                f"{name}: Δ {values['mean_quality_delta']:.4f} ({values['actions']} ações)"
                for name, values in sorted(metrics.get("by_action", {}).items())
            ) or "nenhuma ação com métrica"
            lines.append(f"- {player} — ganho médio por ação: {breakdown}")
        for player, metrics in sorted(report["board_quality_metrics"].items()):
            structural_corr = metrics.get("structural_combat_correlation")
            positional_corr = metrics.get("positional_combat_correlation")
            structural_corr_text = f"{structural_corr:.3f}" if structural_corr is not None else "insuficiente"
            positional_corr_text = f"{positional_corr:.3f}" if positional_corr is not None else "insuficiente"
            lines.append(
                f"- {player} — rounds avaliados: {metrics.get('combat_round_samples', 0)}; "
                f"correlação estrutural/combate: {structural_corr_text}; "
                f"posicional/combate: {positional_corr_text}."
            )
            for outcome in ("positive", "negative"):
                structural_mean = metrics.get(f"mean_structural_score_before_{outcome}_combat")
                positional_mean = metrics.get(f"mean_positional_score_before_{outcome}_combat")
                lines.append(
                    f"- {player} — combate {outcome}: score estrutural prévio "
                    f"{structural_mean:.3f}" if structural_mean is not None
                    else f"- {player} — combate {outcome}: sem amostra estrutural prévia"
                )
                if positional_mean is not None:
                    lines.append(f"  score posicional prévio {positional_mean:.3f}")
        lines += ["", "A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.", ""]

    if report.get("item_state_metrics"):
        lines += ["## Auditoria de itens e componentes", "",
                  "| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player, metrics in sorted(report["item_state_metrics"].items()):
            final = metrics.get("final_snapshot") or {}
            evidence = "OK" if metrics.get("item_evidence_available") else "INCOMPLETA"
            lines.append(
                f"| {player} | {metrics.get('snapshots', 0)} | {evidence} "
                f"({metrics.get('snapshots_with_item_evidence', 0)}) | "
                f"{final.get('board_equipped_items', '—')} | {final.get('bench_equipped_items', '—')} | "
                f"{final.get('bag_item_count', '—')} | {final.get('component_count', '—')} | "
                f"{metrics.get('peak_equipped_items', 0)} | {metrics.get('peak_bag_items', 0)} |"
            )
            item_ids = ", ".join(metrics.get("distinct_equipped_item_ids", [])) or "nenhum observado"
            events = ", ".join(f"{name}: {count}" for name, count in sorted(metrics.get("item_events", {}).items())) or "nenhum evento"
            lines.append(f"- {player} — IDs equipados observados: {item_ids}; eventos: {events}.")
            lines.append(
                f"- {player} — bigornas: {metrics.get('anvil_choices', 0)} escolhas; "
                f"craft/equip: {metrics.get('craft_actions', 0)} "
                f"(conversões observadas: {metrics.get('successful_crafts', 0)}); componentes persistentes entre rounds: "
                f"{', '.join(metrics.get('components_persisted_multiple_rounds', [])) or 'nenhum observado'}."
            )
            if metrics.get("component_conversion_review"):
                lines.append(f"- {player} — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.")
            for choice in metrics.get("anvil_decisions", []):
                lines.append(
                    f"- {player} — bigorna {choice.get('round')} step {choice.get('step')}: "
                    f"seleção {choice.get('selected') or '—'} entre {', '.join(choice.get('options', [])) or 'opções ausentes'}; "
                    f"consistente: {choice.get('selection_in_options') if choice.get('selection_in_options') is not None else 'inconclusivo'}; "
                    f"fit {choice.get('item_fit') if choice.get('item_fit') is not None else '—'}."
                )
        lines += ["", "Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.", ""]

    if report.get("team_progression_metrics"):
        lines += ["## Evolução estratégica por jogador e estágio", "",
                  "| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|"]
        for player, metrics in sorted(report["team_progression_metrics"].items()):
            for stage_name, stage in sorted(metrics.get("stages", {}).items()):
                lines.append(
                    f"| {player} | {stage_name} | {stage['actions']} | {stage['board_strength_delta']:.3f} | "
                    f"{stage['bench_potential_delta']:.3f} | {stage.get('board_two_star_start', 0)} → {stage.get('board_two_star_end', 0)} | "
                    f"{stage.get('pairs_start', 0)} → {stage.get('pairs_end', 0)} | "
                    f"{float(stage.get('board_occupancy_start') or 0):.0%} → {float(stage.get('board_occupancy_end') or 0):.0%} | "
                    f"{stage.get('gold_start', '—')} → {stage.get('gold_end', '—')} | {stage['gold_spent']} | "
                    f"{stage.get('level_start', '—')} → {stage.get('level_end', '—')} | "
                    f"{stage.get('mean_positioning_delta', 0.0):.3f} | {stage.get('mean_combat_reward', 0.0):.3f} |"
                )
            classes = ", ".join(f"{name}: {count}" for name, count in sorted(metrics.get("purchase_marginal_classes", {}).items())) or "nenhuma compra classificada"
            lines.append(f"- {player} — valor marginal das compras: {classes}; mudanças de composição: {metrics.get('composition_direction_changes', 0)}; posicionamento melhorou em {metrics.get('positioning_improved_actions', 0)} ações e piorou em {metrics.get('positioning_worsened_actions', 0)}.")
            lines.append(f"- {player} — estado final: ouro {metrics.get('final_gold', '—')}, nível {metrics.get('final_level', '—')}, vida {metrics.get('final_hp', '—')}, colocação {metrics.get('final_placement', '—')}.")
        lines += ["", "Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.", ""]

    if report.get("purchase_sequence_metrics"):
        lines += ["## Auditoria de compras e vendas", "",
                  "| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for player, metrics in sorted(report["purchase_sequence_metrics"].items()):
            categories = metrics.get("classified_sales", {})
            lines.append(
                f"| {player} | {metrics['buys']} | {metrics['sells']} | "
                f"{metrics['reversed_1']} | {metrics['reversed_2']} | {metrics['reversed_4']} | "
                f"{categories.get('PAIR_OR_UPGRADE', 0)} | {categories.get('EXPERIMENTAL_REPLACED', 0)} | "
                f"{categories.get('COMP_TRANSITION', 0)} | {categories.get('BENCH_CAPACITY', 0)} | "
                f"{categories.get('ECONOMIC_NEED', 0)} | {categories.get('UNJUSTIFIED_REVIEW', 0)} | "
                f"{metrics['net_gold_lost_reversed']} |"
            )
        ignored_pre_decision = sum(
            int(metrics.get("core_pair_sales_before_comp_decision_ignored", 0))
            for metrics in report["purchase_sequence_metrics"].values()
        )
        decisions = ", ".join(
            f"{player}: {metrics.get('composition_decision_round') or 'sem decisão observada'}"
            for player, metrics in sorted(report["purchase_sequence_metrics"].items())
        )
        for player, metrics in sorted(report["purchase_sequence_metrics"].items()):
            for sale in metrics.get("sale_review_records", []):
                comp = sale.get("compensation") or {}
                lines.append(
                    f"- {player} — venda {sale.get('champion')} ({sale.get('round')}, step {sale.get('step')}): "
                    f"core={sale.get('core_sale_candidate')}, par={sale.get('pair_loss_candidate')}, "
                    f"compensada={sale.get('compensated')}; ganho tabuleiro={comp.get('immediate_board_gain')}, "
                    f"sinergia={comp.get('immediate_synergy_gain')}, posicionamento={comp.get('immediate_positioning_gain')}, "
                    f"compensações posteriores={len(comp.get('future', []))}."
                )
        lines += ["", f"Vendas de core/pares ignoradas antes da decisão da composição: **{ignored_pre_decision}**.",
                  f"Round da decisão por jogador: {decisions}.",
                  "As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.",
                  "Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.",
                  "Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.", ""]
    if report.get("purchase_unit_lifecycle"):
        lines += ["", "## Ciclo de vida de compras, unidades e custo de oportunidade", "",
                  "| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |",
                  "|---|---:|---:|---:|---:|---:|---:|"]
        for player, audit in sorted(report["purchase_unit_lifecycle"].items()):
            tx = audit.get("transaction_counts", {})
            timeline = audit.get("unit_timeline", [])
            lines.append(
                f"| {player} | {tx.get('buy_executed', 0)} | "
                f"{tx.get('buy_inconclusive', 0) + tx.get('buy_failed_or_rolled_back', 0)} | "
                f"{tx.get('sell_executed', 0)} | {tx.get('buy_rolled_back', 0) + tx.get('sell_rolled_back', 0)} | "
                f"{len(timeline)} | {len(audit.get('anomalies', []))} |"
            )
            for item in audit.get("opportunity_cost", []):
                lines.append(
                    f"- {player} — {item.get('action')} ({item.get('round')}, step {item.get('step')}): "
                    f"ouro gasto realizado={item.get('realized_gold_spent')}, "
                    f"ouro recuperado={item.get('realized_gold_recovered')}, "
                    f"juros observados perdidos={item.get('observed_interest_loss')}, "
                    f"Δ XP={item.get('xp_delta')}, Δ nível={item.get('level_delta')}, "
                    f"custo potencial={item.get('potential_cost') or 'não estimado'}."
                )
            for anomaly in audit.get("anomalies", []):
                lines.append(
                    f"- {player} — anomalia candidata {anomaly.get('code')} (step {anomaly.get('step')}): "
                    f"{anomaly.get('evidence') or anomaly.get('champion') or anomaly.get('action') or 'evidência incompleta'}."
                )
        lines += [
            "",
            "Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.",
            "Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.",
            "Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.",
            "",
        ]

    if report.get("behavior_loop_audit"):
        lines += [
            "", "## Loops, indecisão e comportamento estratégico", "",
            "| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for player, audit in sorted(report["behavior_loop_audit"].items()):
            counts = audit.get("alert_counts", {})
            lines.append(
                f"| {player} | {audit.get('actions', 0)} | {len(audit.get('alerts', []))} | "
                f"{counts.get('REPEATED_NO_STATE_CHANGE', 0)} | {counts.get('RECURRING_TACTICAL_STATE', 0)} | "
                f"{counts.get('BUY_SELL_REBUY', 0)} | {counts.get('REROLL_WITHOUT_BOARD_PROGRESS', 0)} | "
                f"{counts.get('XP_REROLL_ALTERNATION', 0)} | {counts.get('COMPOSITION_PIVOT_WITHOUT_GAIN', 0)} | "
                f"{counts.get('COMPOSITION_PIVOT_WITHOUT_NEW_EVIDENCE', 0)} | "
                f"{counts.get('UNIT_LOCATION_OSCILLATION', 0)} | {counts.get('LOW_VIABILITY_PLAN_PERSISTENCE', 0)} |"
            )
            for round_id, action_counts in sorted(audit.get("round_action_counts", {}).items()):
                action_summary = ", ".join(f"{action}={count}" for action, count in sorted(action_counts.items()))
                lines.append(f"- **{player} · round {round_id}** — ações: {action_summary or 'sem dados'}.")
            for alert in audit.get("alerts", []):
                evidence = ", ".join(
                    f"step {item.get('step')} {item.get('action')}"
                    for item in alert.get("evidence", [])
                )
                lines.append(
                    f"- **{player} · {alert.get('code')} ({alert.get('severity')})** — "
                    f"{alert.get('classification')}; confiança={alert.get('confidence')}; "
                    f"janela={evidence or 'sem referência'}. {alert.get('explanation')} "
                    f"Custo realizado observado={alert.get('realized_cost') if alert.get('realized_cost') is not None else 'indisponível'}."
                )
        lines += [
            "",
            "Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.",
            "Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.",
            "",
        ]

    if report["issues"]:
        lines += ["## Achados", "", "| Severidade | Jogador | Round | Step | Código | Descrição |",
                  "|---|---|---:|---:|---|---|"]
        for item in report["issues"]:
            message = item["message"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {item['severity']} | {item['player']} | {item['round']} | {item['step'] if item['step'] is not None else '—'} | {item['code']} | {message} |")
    else:
        lines += ["Nenhum problema detectável pelos campos disponíveis. Isso não prova ausência de bugs.", ""]
    if report["notes"]:
        lines += ["", "## Limitações e melhorias de instrumentação", ""]
        lines.extend(f"- {note}" for note in report["notes"])
    lines += ["", "## Como interpretar", "",
              "- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.",
              "- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.",
              "- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.",
              "- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.",
              "- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.",
              "- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.",
              "- A geometria nativa 4x7 row-major, combinada às regras de PositioningEngine, BoardEvaluation e NativeSpatialContext, estabelece as linhas 0-1 como frontline; o Viewer só aplica essa convenção após validar o contrato geométrico do snapshot.",
              "- Alertas role/linha com orientação comprovada são revisões estruturais de baixa severidade, não erros táticos: alcance, ameaças e proteção contextual ainda precisam de evidência.",
              "- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.", ""]
    return "\n".join(lines)



def markdown_full_report(report: dict) -> str:
    """Build a compact human-readable report without embedding raw JSON snapshots."""
    lines = [
        markdown_report(report),
        "",
        "---",
        "",
        "## Evidências resumidas dos achados",
        "",
        "O relatório apresenta métricas agregadas e a timeline em tabelas. "
        "Esta seção complementa apenas os achados com o contexto mínimo da decisão; "
        "snapshots, máscaras brutas e diagnósticos completos não são duplicados em Markdown.",
        "",
    ]

    issues = report.get("issues", [])
    decision_lookup = None
    if issues:
        # Keep the issue-to-decision lookup on disk. A Python dict duplicated
        # every large decision payload while the replayable timeline was already
        # available in SQLite-backed storage.
        try:
            from viewer.partitioned_artifacts import connect_temporary_sqlite
        except ImportError:
            from partitioned_artifacts import connect_temporary_sqlite
        decision_lookup = connect_temporary_sqlite()
        decision_lookup.execute("PRAGMA temp_store=FILE")
        decision_lookup.execute(
            "CREATE TABLE decisions (identity_key TEXT PRIMARY KEY, payload TEXT NOT NULL) WITHOUT ROWID"
        )
        for decision in report.get("decision_timeline", []):
            key = (
                str(decision.get("player")),
                str(decision.get("round")),
                decision.get("step"),
            )
            decision_lookup.execute(
                "INSERT INTO decisions(identity_key, payload) VALUES (?, ?) "
                "ON CONFLICT(identity_key) DO UPDATE SET payload=excluded.payload",
                (
                    json.dumps(key, ensure_ascii=False, separators=(",", ":"), default=str),
                    json.dumps(
                        {
                            field: decision.get(field)
                            for field in (
                                "action_name", "raw_action", "strategy", "strategy_reason",
                                "decision_context", "legal_action_audit",
                                "reward_components", "unit_changes",
                            )
                        },
                        ensure_ascii=False, separators=(",", ":"), default=str,
                    ),
                ),
            )
        decision_lookup.commit()

    def compact(value, limit=5):
        if value is None:
            return "—"
        if isinstance(value, dict):
            parts = [
                f"{key}={item}" for key, item in value.items()
                if isinstance(item, (str, int, float, bool)) or item is None
            ][:limit]
            return ", ".join(parts) if parts else f"{len(value)} campos"
        if isinstance(value, (list, tuple, set)):
            return f"{len(value)} itens"
        return str(value).replace("|", "/").replace("\n", " ")[:180]

    if not issues:
        lines.append("Nenhum achado registrado.")
    else:
        for issue in issues:
            key = (
                str(issue.get("player")),
                str(issue.get("round")),
                issue.get("step"),
            )
            decision_row = decision_lookup.execute(
                "SELECT payload FROM decisions WHERE identity_key=?",
                (json.dumps(key, ensure_ascii=False, separators=(",", ":"), default=str),),
            ).fetchone()
            decision = json.loads(decision_row[0]) if decision_row else {}
            context = decision.get("decision_context") or {}
            legal = decision.get("legal_action_audit") or {}
            rewards = decision.get("reward_components") or {}
            changes = decision.get("unit_changes") or {}
            added = [unit.get("name") or unit.get("champion_id") or unit.get("uuid")
                     for unit in changes.get("added", []) if isinstance(unit, dict)]
            removed = [unit.get("name") or unit.get("champion_id") or unit.get("uuid")
                       for unit in changes.get("removed", []) if isinstance(unit, dict)]

            lines += [
                f"### {issue.get('severity', '—')} · {issue.get('code', '—')} · "
                f"{issue.get('player', '—')} · {issue.get('round', '—')} · "
                f"step {issue.get('step', '—')}",
                "",
                str(issue.get("message", "Sem descrição.")).replace("\n", " "),
            ]
            if decision:
                lines += [
                    f"- Decisão: **{decision.get('action_name') or decision.get('raw_action') or '—'}** "
                    f"· estratégia {decision.get('strategy') or '—'} "
                    f"· motivo {decision.get('strategy_reason') or '—'}",
                    f"- Estado: HP {context.get('hp', '—')}, nível {context.get('level', '—')}, "
                    f"ouro {context.get('gold', '—')}, força {context.get('board_power', '—')}",
                    f"- Composição: {context.get('composition_direction') or '—'} / "
                    f"{context.get('composition_focus') or '—'}",
                    f"- Legalidade: tipo permitido {legal.get('chosen_type_enabled', '—')}, "
                    f"ação validada {legal.get('chosen_action_fully_validated', '—')}",
                    f"- Recompensas: ação {rewards.get('action', '—')}, combate "
                    f"{rewards.get('combat', '—')}, colocação {rewards.get('placement', '—')}",
                    f"- Unidades: +{compact(added)} / -{compact(removed)}",
                ]
            evidence = issue.get("evidence")
            if isinstance(evidence, dict) and evidence:
                summary = compact(evidence, limit=8)
                lines.append(f"- Evidência adicional: {summary}")
            lines.append("")

    lines += [
        "## Arquivos e rastreabilidade",
        "",
        f"- Jogadores analisados: {len(report.get('players_seen', []))}",
        f"- Entradas analisadas: {report.get('entries_read', 0)}",
        f"- Decisões únicas estruturadas: {len(report.get('decision_timeline', []))}",
        f"- Reconstruções textuais corroborativas (não somadas): {len(report.get('text_decision_timeline', []))}",
        f"- Achados: {len(issues)}",
        "- Os arquivos estruturados de origem permanecem separados deste relatório.",
        "- Campos ausentes são exibidos como “—”; não são inferidos como zero.",
        "",
    ]
    if decision_lookup is not None:
        decision_lookup.close()
    return "\n".join(lines)


def discover_session_inputs(source: Path) -> tuple[list[Path], list[Path], Path]:
    """Find text logs and structured JSON sidecars, including untracked local files."""
    if source.is_file():
        if source.suffix.lower() not in (".tft", ".json"):
            raise ValueError("a entrada precisa ser uma pasta de sessão, .tft ou .json")
        root = source.parent
        tft_files = [source] if source.suffix.lower() == ".tft" else []
        json_files = [source] if source.suffix.lower() == ".json" else []
        stem = source.stem
        if stem.endswith("_log"):
            sibling_tft = root / f"{stem}.tft"
            sibling_json = root / f"{stem}.json"
            if sibling_tft.exists() and sibling_tft not in tft_files:
                tft_files.append(sibling_tft)
            if sibling_json.exists() and sibling_json not in json_files:
                json_files.append(sibling_json)
        return sorted(set(tft_files)), sorted(set(json_files)), root

    if not source.is_dir():
        raise ValueError(f"caminho não existe: {source}")

    root = source
    metadata_path = root / "metadata.json"
    metadata = {}
    if metadata_path.is_file():
        try:
            loaded = json.loads(metadata_path.read_text(encoding="utf-8-sig"))
            if isinstance(loaded, dict):
                metadata = loaded
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[WARN] Falha lendo metadados {metadata_path}: {exc}", file=sys.stderr)

    def listed_paths(key: str) -> list[Path]:
        values = metadata.get(key) or []
        result = []
        if isinstance(values, list):
            for value in values:
                if isinstance(value, str) and value.strip():
                    candidate = root / value
                    if candidate.is_file():
                        result.append(candidate)
        return result

    tft_files = listed_paths("player_log_files")
    json_files = listed_paths("structured_player_log_files")
    # Union with discovery: sidecars may be local/untracked or absent from older manifests.
    tft_files = sorted(set(tft_files + list(root.glob("player_*_log.tft"))))
    json_files = sorted(set(json_files + list(root.glob("player_*_log.json"))))
    if not tft_files and not json_files:
        tft_files = sorted(root.rglob("player_*_log.tft"))
        json_files = sorted(root.rglob("player_*_log.json"))
    return tft_files, json_files, root


def _looks_like_json_document(path: Path) -> bool:
    try:
        with path.open("r", encoding="utf-8-sig") as stream:
            return stream.read(4096).lstrip().startswith("{")
    except OSError:
        return False


def _player_log_key(path: Path) -> str:
    match = re.search(r"player_(\d+)_log", path.name)
    return match.group(1) if match else path.stem


def audit_session_inputs(
    tft_files: list[Path],
    json_files: list[Path],
    report: dict,
    loop_window: int,
    comp_window: int,
    *,
    start_after: int = 0,
    on_player_complete=None,
) -> int:
    """Audit player artifacts with a resumable boundary after each player."""
    try:
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
    except ImportError:
        from partitioned_artifacts import DiskBackedJsonEntries
    json_by_player = {_player_log_key(path): path for path in json_files}
    sqlite_path = next(
        (parent / "viewer_session.sqlite3" for parent in tft_files[0].parents
         if (parent / "viewer_session.sqlite3").is_file()),
        None,
    ) if tft_files else None
    sqlite_reader = None
    if sqlite_path is not None:
        from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader, SQLitePlayerEventEntries
        stat = sqlite_path.stat()
        signature = (int(stat.st_size), int(stat.st_mtime_ns), int(stat.st_ctime_ns))
        cache_key = str(sqlite_path.resolve())
        already_verified = _SQLITE_INTEGRITY_VERIFICATION_CACHE.get(cache_key) == signature
        sqlite_reader = ViewerSQLiteAuditReader(
            sqlite_path, verify_integrity=not already_verified
        )
        _SQLITE_INTEGRITY_VERIFICATION_CACHE[cache_key] = signature
    processed_json = set(json_files) if sqlite_reader is not None else set()
    player_index = 0
    for text_path in tft_files:
        player_index += 1
        if player_index <= start_after:
            continue
        player_key = _player_log_key(text_path)
        sidecar = json_by_player.get(player_key) if sqlite_reader is None else None
        profile_inputs = [text_path]
        if sidecar is not None:
            profile_inputs.append(sidecar)
        if sqlite_reader is not None:
            profile_inputs.append(sqlite_path)
        profile_started = time.perf_counter()
        profile_entries_before = int(report.get("entries_read", 0) or 0)
        profile_bytes = sum(
            path.stat().st_size for path in profile_inputs if path.is_file()
        )
        text_doc = read_json(text_path) if _looks_like_json_document(text_path) else None
        structured_available = False
        if sidecar is not None:
            doc = read_json(sidecar)
            if doc:
                audit_json(sidecar, doc, report, loop_window, comp_window)
                processed_json.add(sidecar)
                structured_available = True
            else:
                report.setdefault("notes", []).append(
                    f"{sidecar.name}: sidecar estruturado inválido; análise estruturada indisponível."
                )
        elif sqlite_reader is not None:
            player_id = int(player_key) - 1 if str(player_key).isdigit() else None
            entries = (
                SQLitePlayerEventEntries(sqlite_reader, player_id)
                if player_id is not None else None
            )
            if entries is not None and len(entries):
                doc = {
                    "schema_version": 2,
                    "match_id": sqlite_reader.match_id,
                    "player_id": player_id,
                    "player_number": player_id + 1,
                    "entries": entries,
                }
                try:
                    audit_json(sqlite_path, doc, report, loop_window, comp_window)
                    structured_available = True
                finally:
                    final_entries = doc.get("entries")
                    if callable(getattr(final_entries, "close", None)):
                        final_entries.close()
            else:
                report.setdefault("notes", []).append(
                    f"{text_path.name}: nenhum player_event no SQLite para o jogador {player_key}."
                )
        elif text_doc:
            audit_json(text_path, text_doc, report, loop_window, comp_window)
            structured_available = True

        # Keep text-only context even when structured SQLite evidence is available.
        if not text_doc:
            timeline_start = len(report.setdefault("decision_timeline", []))
            player_metrics = report.get("elimination_filter", {}).get(f"Jogador {player_key}", {})
            max_active_actions = player_metrics.get("active_action_count") if structured_available else None
            audit_text(text_path, report, max_actions=max_active_actions)
            timeline = report["decision_timeline"]
            if len(timeline) > timeline_start:
                text_timeline = report.setdefault("text_decision_timeline", DiskBackedJsonEntries())
                for event_index in range(timeline_start, len(timeline)):
                    text_timeline.append(timeline[event_index])
                truncate_timeline = getattr(timeline, "truncate", None)
                if callable(truncate_timeline):
                    truncate_timeline(timeline_start)
                else:
                    del timeline[timeline_start:]
            player_text_metrics = report.get("text_log_metrics", {}).get(
                f"Jogador {player_key}", {}
            )
            player_text_timeline = player_text_metrics.pop("timeline", None)
            if callable(getattr(player_text_timeline, "close", None)):
                player_text_timeline.close()
        elif sidecar is not None:
            report.setdefault("notes", []).append(
                f"{text_path.name}: JSON estruturado duplicado; priorizado {sidecar.name}."
            )
        profile_duration = time.perf_counter() - profile_started
        profile_records = max(
            0, int(report.get("entries_read", 0) or 0) - profile_entries_before
        )
        report.setdefault("player_log_profile", []).append({
            "batch_index": player_index,
            "player_key": str(player_key),
            "input_files": [path.name for path in profile_inputs],
            "input_bytes": profile_bytes,
            "records_processed": profile_records,
            "duration_seconds": round(profile_duration, 6),
            "records_per_second": (
                round(profile_records / profile_duration, 3)
                if profile_duration > 0 else None
            ),
        })
        if callable(on_player_complete):
            on_player_complete(player_index)

    for path in json_files:
        if path in processed_json:
            continue
        if any(_player_log_key(tft) == _player_log_key(path) for tft in tft_files):
            continue
        player_index += 1
        if player_index <= start_after:
            continue
        profile_started = time.perf_counter()
        profile_entries_before = int(report.get("entries_read", 0) or 0)
        profile_bytes = path.stat().st_size if path.is_file() else 0
        doc = read_json(path)
        if doc:
            audit_json(path, doc, report, loop_window, comp_window)
        profile_duration = time.perf_counter() - profile_started
        profile_records = max(
            0, int(report.get("entries_read", 0) or 0) - profile_entries_before
        )
        report.setdefault("player_log_profile", []).append({
            "batch_index": player_index,
            "player_key": str(_player_log_key(path)),
            "input_files": [path.name],
            "input_bytes": profile_bytes,
            "records_processed": profile_records,
            "duration_seconds": round(profile_duration, 6),
            "records_per_second": (
                round(profile_records / profile_duration, 3)
                if profile_duration > 0 else None
            ),
        })
        if callable(on_player_complete):
            on_player_complete(player_index)
    if sqlite_reader is not None:
        sqlite_reader.close()
    return player_index



def add_buy_xp_coverage_report(markdown_documents: dict[str, str]) -> None:
    """Generate the BUY_XP diagnostic from the action/economy reports in this run."""
    actions_markdown = markdown_documents.get("audit_acoes.md", "")
    economy_markdown = markdown_documents.get("audit_economia.md", "")
    try:
        from scripts.audit_buy_xp_coverage import (
            analyze_buy_xp_audit, render_markdown,
        )
    except ImportError:  # Executed directly as scripts/audit_viewer_match.py
        from audit_buy_xp_coverage import analyze_buy_xp_audit, render_markdown

    with tempfile.TemporaryDirectory(prefix="tft-buy-xp-audit-") as temp:
        temp_root = Path(temp)
        actions_path = temp_root / "audit_acoes.md"
        economy_path = temp_root / "audit_economia.md"
        actions_path.write_text(actions_markdown, encoding="utf-8")
        economy_path.write_text(economy_markdown, encoding="utf-8")
        result = analyze_buy_xp_audit(actions_path, economy_path)
    markdown_documents["audit_buy_xp.md"] = render_markdown(result)

def add_hold_baseline_report(markdown_documents: dict[str, str]) -> None:
    """Generate the HOLD baseline diagnostic from this run's action/economy reports."""
    actions_markdown = markdown_documents.get("audit_acoes.md", "")
    economy_markdown = markdown_documents.get("audit_economia.md", "")
    try:
        from scripts.audit_hold_baseline import analyze_hold_audit, render_markdown
    except ImportError:  # Executed directly as scripts/audit_viewer_match.py
        from audit_hold_baseline import analyze_hold_audit, render_markdown

    with tempfile.TemporaryDirectory(prefix="tft-hold-audit-") as temp:
        temp_root = Path(temp)
        actions_path = temp_root / "audit_acoes.md"
        economy_path = temp_root / "audit_economia.md"
        actions_path.write_text(actions_markdown, encoding="utf-8")
        economy_path.write_text(economy_markdown, encoding="utf-8")
        result = analyze_hold_audit(actions_path, economy_path)
    markdown_documents["audit_hold.md"] = render_markdown(result)





def split_markdown_into_three_parts(markdown: str) -> list[str]:
    """Split Markdown at section headings, preserving content and table blocks."""
    import re

    if not markdown:
        return ["", "", ""]
    boundaries = [m.start() for m in re.finditer(r"(?m)^#{2,3}\s+.+$", markdown)]
    if len(boundaries) < 2:
        raise ValueError("relatório não possui seções suficientes para divisão segura")
    total = len(markdown)
    # Keep the preamble (title/introduction) with the first complete section.
    # Splitting at the first heading would create a metadata-only first part.
    first_candidates = boundaries[1:]
    if not first_candidates:
        raise ValueError("não foi possível encontrar três partes não vazias")
    first = min(first_candidates, key=lambda point: abs(point - total / 3))
    later = [point for point in boundaries if point > first]
    if not later:
        raise ValueError("não foi possível encontrar três partes não vazias")
    second = min(later, key=lambda point: abs(point - 2 * total / 3))
    parts = [markdown[:first], markdown[first:second], markdown[second:]]
    if any(not part.strip() for part in parts):
        raise ValueError("a divisão produziria uma parte vazia")
    return parts


_SQLITE_INTEGRITY_VERIFICATION_CACHE: dict[str, tuple[int, int, int]] = {}


class _ReplayableSQLiteTableRecords:
    """Re-open a read-only SQLite stream for each audit consumer."""

    def __init__(self, database_path: Path, method_name: str):
        self.database_path = Path(database_path)
        self.method_name = method_name
        self.errors: list[str] = []

    def __bool__(self) -> bool:
        return self.database_path.is_file()

    def _open_reader(self):
        from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader
        stat = self.database_path.stat()
        signature = (int(stat.st_size), int(stat.st_mtime_ns), int(stat.st_ctime_ns))
        key = str(self.database_path.resolve())
        verified = _SQLITE_INTEGRITY_VERIFICATION_CACHE.get(key) == signature
        reader = ViewerSQLiteAuditReader(
            self.database_path, verify_integrity=not verified
        )
        _SQLITE_INTEGRITY_VERIFICATION_CACHE[key] = signature
        return reader

    def __iter__(self):
        with self._open_reader() as reader:
            yield from getattr(reader, self.method_name)()


class _ReplayableSQLiteEvaluatorContextRecords(_ReplayableSQLiteTableRecords):
    """Preserve the legacy evaluator filter and sequence validation on SQLite."""

    def __init__(self, database_path: Path):
        super().__init__(database_path, "iter_decision_context")
        self._count: int | None = None
        self._verified = False
        self.sequence_validation = None
        self.global_sequence_validation = None

    def __iter__(self):
        from viewer.partitioned_artifacts import _DiskBackedDecisionSequenceValidation
        from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader

        validator = _DiskBackedDecisionSequenceValidation() if not self._verified else None
        count = 0
        try:
            with self._open_reader() as reader:
                for record in reader.iter_decision_context():
                    if validator is not None:
                        validator.add(record)
                    if record.get("record_type") == "policy_decision_context":
                        count += 1
                        yield record
            if validator is not None:
                self.sequence_validation = validator.result()
                self.global_sequence_validation = validator.global_result()
            self._verified = True
            self._count = count
        finally:
            if validator is not None:
                validator.close()

    def __len__(self) -> int:
        if self._count is None:
            self._count = sum(1 for _ in self)
        return self._count


def build_sqlite_session_events_audit(session_root: Path) -> tuple[dict, str] | None:
    """Summarize session-wide event ordering and durable Viewer persistence failures."""
    database_path = session_root / "viewer_session.sqlite3"
    if not database_path.is_file():
        return None

    event_records = _ReplayableSQLiteTableRecords(database_path, "iter_session_events")
    event_types = Counter()
    previous_sequence = None
    first_sequence = None
    last_sequence = None
    gaps = duplicates = out_of_order = total = 0
    for record in event_records:
        total += 1
        event_types[str(record.get("event_type") or "not_provided")] += 1
        sequence = record.get("sequence_id")
        if type(sequence) is not int:
            continue
        if first_sequence is None:
            first_sequence = sequence
        if previous_sequence is not None:
            if sequence == previous_sequence:
                duplicates += 1
            elif sequence < previous_sequence:
                out_of_order += 1
            elif sequence > previous_sequence + 1:
                gaps += sequence - previous_sequence - 1
        previous_sequence = sequence
        last_sequence = sequence

    persistence_records = _ReplayableSQLiteTableRecords(database_path, "iter_persistence_errors")
    persistence_by_type = Counter()
    persistence_samples = []
    persistence_total = 0
    for record in persistence_records:
        persistence_total += 1
        artifact_type = str(record.get("artifact_type") or "unknown")
        persistence_by_type[artifact_type] += 1
        if len(persistence_samples) < 20:
            persistence_samples.append({
                "artifact_type": artifact_type,
                "source_sequence": record.get("source_sequence"),
                "error": str(record.get("error") or ""),
            })

    metrics = {
        "session_event_count": total,
        "event_type_counts": dict(event_types),
        "first_sequence": first_sequence,
        "last_sequence": last_sequence,
        "sequence_gap_count": gaps,
        "sequence_duplicate_count": duplicates,
        "sequence_out_of_order_count": out_of_order,
        "persistence_error_count": persistence_total,
        "persistence_errors_by_artifact": dict(persistence_by_type),
        "persistence_error_samples": persistence_samples,
    }
    lines = [
        "# Eventos globais e integridade da persistência do Viewer",
        "",
        f"- Eventos globais registrados: {total}.",
        f"- Intervalo de sequência: {first_sequence if first_sequence is not None else 'indisponível'}–{last_sequence if last_sequence is not None else 'indisponível'}.",
        f"- Lacunas de sequência: {gaps}; duplicadas adjacentes: {duplicates}; fora de ordem: {out_of_order}.",
        f"- Falhas de persistência registradas: {persistence_total}.",
        "",
        "## Tipos de eventos",
        "",
        "| Tipo | Registros |",
        "|---|---:|",
    ]
    lines.extend(f"| {kind} | {count} |" for kind, count in sorted(event_types.items()))
    lines.extend(["", "## Falhas de persistência por artefato", "", "| Artefato | Falhas |", "|---|---:|"])
    lines.extend(
        f"| {kind} | {count} |"
        for kind, count in sorted(persistence_by_type.items())
    )
    if persistence_samples:
        lines.extend(["", "### Amostras de falhas", ""])
        for item in persistence_samples:
            message = item["error"].replace("|", "\\|").replace("\n", " ")
            lines.append(
                f"- **{item['artifact_type']}** · sequência {item['source_sequence']}: {message}"
            )
    lines.append("")
    return metrics, "\n".join(lines)


def _accumulate_positioning_comparison(policy_output: dict, statuses: Counter, reasons: Counter) -> None:
    """Summarize the Viewer-only PPO versus native positioning proposal comparison."""
    if not isinstance(policy_output, dict):
        statuses["invalid_policy_output"] += 1
        return
    comparison = policy_output.get("positioning_policy_comparison")
    if not isinstance(comparison, dict):
        statuses["not_recorded"] += 1
        return
    status = comparison.get("status")
    statuses[
        status if isinstance(status, str) and status in {"match", "divergence", "inconclusive"}
        else "unknown"
    ] += 1
    reason = comparison.get("reason")
    reasons[reason if isinstance(reason, str) and reason else "reason_unavailable"] += 1


def build_decision_context_audit(session_root: Path) -> tuple[dict, str] | None:
    """Validate and summarize the exact inference-context stream without loading it all."""
    sqlite_path = session_root / "viewer_session.sqlite3"
    manifest_path = session_root / "decision_context.manifest.json"
    if sqlite_path.is_file():
        records = _ReplayableSQLiteTableRecords(sqlite_path, "iter_decision_context")
        source_name = sqlite_path.name
        orphaned_parts = []
    else:
        # Historical sessions remain readable; newly recorded sessions must
        # use SQLite and never reconstruct/import JSONL sidecars.
        from viewer.partitioned_artifacts import (
            find_orphaned_jsonl_parts, iter_partitioned_jsonl,
            recover_partitioned_jsonl,
        )
        if not manifest_path.is_file():
            return None
        manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
        orphaned_parts = find_orphaned_jsonl_parts(manifest_path)
        has_uncommitted_tail = any(
            (session_root / part["path"]).stat().st_size != int(part["size_bytes"])
            for part in manifest_data.get("parts", [])
            if (session_root / part["path"]).is_file()
        )
        if orphaned_parts or has_uncommitted_tail:
            manifest_data = recover_partitioned_jsonl(manifest_path)
            orphaned_parts = find_orphaned_jsonl_parts(manifest_path)
        records = iter_partitioned_jsonl(manifest_path, verify=False)
        source_name = manifest_path.name
    records_by_player = {}
    producers = Counter()
    namespaces = Counter()
    future_projection_status = Counter()
    policy_logit_heads = Counter()
    viewer_only_context_count = 0
    missing_input_fields = Counter()
    positioning_comparison_statuses = Counter()
    positioning_comparison_reasons = Counter()
    total = 0
    for record in records:
        total += 1
        player = str(record.get("player_id", "unknown"))
        state = records_by_player.setdefault(player, {
            "count": 0, "sequence_counts": Counter(), "last_sequence": None,
            "out_of_order": 0, "observation_shapes": set(),
            "semantic_hashes": set(),
        })
        state["count"] += 1
        sequence = record.get("player_decision_sequence")
        if isinstance(sequence, int):
            state["sequence_counts"][sequence] += 1
            previous_sequence = state["last_sequence"]
            if previous_sequence is not None and sequence < previous_sequence:
                state["out_of_order"] += 1
            state["last_sequence"] = sequence
        observation = (record.get("policy_input") or {}).get("observation")
        if isinstance(observation, list):
            shape = [len(observation)]
            if observation and isinstance(observation[0], list):
                shape.append(len(observation[0]))
            state["observation_shapes"].add(tuple(shape))
        semantic = (record.get("policy_input") or {}).get("semantic_state") or {}
        for digest in semantic.get("hashes", []) if isinstance(semantic.get("hashes"), list) else []:
            state["semantic_hashes"].add(str(digest))
        provenance = record.get("native_provenance") or {}
        producers[str(provenance.get("producer") or "not_provided")] += 1
        namespaces[str(provenance.get("source_namespace") or "not_provided")] += 1
        future_projection_status[str(
            (record.get("future_projection_delivery") or {}).get("status") or "not_provided"
        )] += 1
        viewer_only_context_count += int(
            record.get("viewer_only_context_not_passed_to_policy") is not None
        )
        policy_output = record.get("policy_output") or {}
        _accumulate_positioning_comparison(
            policy_output, positioning_comparison_statuses, positioning_comparison_reasons
        )
        for distribution in policy_output.get("distributions", []) if isinstance(policy_output.get("distributions"), list) else []:
            if isinstance(distribution, dict) and distribution.get("logits") is not None:
                policy_logit_heads[str(distribution.get("head") or "unknown")] += 1
        for field in ("observation", "action_masks", "semantic_state"):
            if field not in (record.get("policy_input") or {}):
                missing_input_fields[field] += 1

    player_summary = {}
    gap_count = 0
    for player, state in sorted(records_by_player.items(), key=lambda item: int(item[0]) if item[0].isdigit() else 9999):
        sequences = sorted(state["sequence_counts"])
        gaps = sum(max(0, right - left - 1) for left, right in zip(sequences, sequences[1:]))
        gap_count += gaps
        player_summary[player] = {
            "decision_count": state["count"],
            "player_sequence_gaps": gaps,
            "player_sequence_duplicates": sum(state["sequence_counts"].values()) - len(sequences),
            "player_sequence_out_of_order": state["out_of_order"],
            "observation_shapes": [list(shape) for shape in sorted(state["observation_shapes"])],
            "semantic_hash_count": len(state["semantic_hashes"]),
        }
    metrics = {
        "manifest": source_name,
        "record_count": total,
        "players": player_summary,
        "producer_counts": dict(producers),
        "source_namespace_counts": dict(namespaces),
        "future_projection_status_counts": dict(future_projection_status),
        "viewer_only_context_record_count": viewer_only_context_count,
        "policy_logit_head_counts": dict(policy_logit_heads),
        "positioning_comparison_status_counts": dict(positioning_comparison_statuses),
        "positioning_comparison_reason_counts": dict(positioning_comparison_reasons),
        "missing_policy_input_fields": dict(missing_input_fields),
        "player_sequence_gap_count": gap_count,
        "player_sequence_duplicate_count": sum(
            values["player_sequence_duplicates"] for values in player_summary.values()
        ),
        "player_sequence_out_of_order_count": sum(
            values["player_sequence_out_of_order"] for values in player_summary.values()
        ),
        "integrity_verified": True,
        "integrity_method": "PRAGMA integrity_check" if source_name == "viewer_session.sqlite3" else "partition_manifest",
        "orphaned_parts": orphaned_parts,
    }
    lines = [
        "# Contexto exato entregue à IA",
        "",
        f"- Decisões registradas: {total}.",
        f"- Jogadores com decisões: {len(player_summary)}.",
        f"- Lacunas de sequência por jogador: {gap_count}.",
        f"- Sequências duplicadas: {sum(values['player_sequence_duplicates'] for values in player_summary.values())}.",
        f"- Sequências fora de ordem: {sum(values['player_sequence_out_of_order'] for values in player_summary.values())}.",
        (
            "- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only."
            if source_name == "viewer_session.sqlite3"
            else "- Integridade dos artefatos: SHA-256 e contagens verificados."
        ),
        f"- Partes órfãs de gravações interrompidas: {len(orphaned_parts)}.",
        "",
        "## Decisões por jogador",
        "",
        "### PPO × proposta nativa de posicionamento",
        "",
        (
            "- Comparações: "
            + ", ".join(
                f"{status}={count}"
                for status, count in sorted(positioning_comparison_statuses.items())
            )
            + "."
            if positioning_comparison_statuses else
            "- Nenhuma comparação de posicionamento foi registrada."
        ),
        (
            "- Motivos: "
            + ", ".join(
                f"{reason}={count}"
                for reason, count in sorted(positioning_comparison_reasons.items())
            )
            + "."
            if positioning_comparison_reasons else
            "- Motivos indisponíveis."
        ),
        "",
        "| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |",
        "|---|---:|---:|---:|---:|---|---:|",
    ]
    for player, values in player_summary.items():
        shapes = ", ".join("×".join(map(str, shape)) for shape in values["observation_shapes"]) or "indisponível"
        lines.append(
            f"| {player} | {values['decision_count']} | {values['player_sequence_gaps']} | "
            f"{values['player_sequence_duplicates']} | {values['player_sequence_out_of_order']} | "
            f"{shapes} | {values['semantic_hash_count']} |"
        )
    lines.extend(["", "## Projeções futuras e contexto disponível", ""])
    lines.extend(
        f"- Projeções futuras {key}: {value}"
        for key, value in sorted(future_projection_status.items())
    )
    lines.append(
        f"- Registros com contexto adicional disponível apenas ao Viewer: {viewer_only_context_count}."
    )
    lines.extend(
        f"- Cabeça de política com logits capturados ({key}): {value}"
        for key, value in sorted(policy_logit_heads.items())
    )
    lines.extend(["", "## Proveniência nativa", ""])
    lines.extend(f"- Producer {key}: {value}" for key, value in sorted(producers.items()))
    lines.extend(["", "## Namespace de origem", ""])
    lines.extend(f"- {key}: {value}" for key, value in sorted(namespaces.items()))
    lines.extend(["", "## Integridade do payload", ""])
    if missing_input_fields:
        lines.append(f"- Campos de entrada ausentes: {dict(missing_input_fields)}.")
    else:
        lines.append("- Todos os registros contêm observação, máscaras e estado semântico.")
    lines.extend([
        "",
        ("O payload completo, sem resumo ou arredondamento, está no SQLite da sessão."
         if source_name == "viewer_session.sqlite3" else
         "O payload completo, sem resumo ou arredondamento, está nos arquivos "
         "decision_context.part-*.jsonl; o manifesto lista a ordem e os hashes."),
        "",
    ])
    return metrics, "\n".join(lines)



class _ReplayableEvaluatorContextRecords:
    """Replay the filtered context stream without retaining all source envelopes."""

    def __init__(self, manifest_path: Path):
        self.manifest_path = manifest_path
        self._count: int | None = None
        self._verified = False

    def __bool__(self) -> bool:
        return self.manifest_path.is_file()

    def __iter__(self):
        from viewer.partitioned_artifacts import (
            _DiskBackedDecisionSequenceValidation,
            iter_partitioned_jsonl,
        )

        count = 0
        validator = _DiskBackedDecisionSequenceValidation() if not self._verified else None
        try:
            for record in iter_partitioned_jsonl(self.manifest_path, verify=not self._verified):
                if validator is not None:
                    validator.add(record)
                if (
                    isinstance(record, dict)
                    and record.get("record_type") == "policy_decision_context"
                ):
                    count += 1
                    yield record
            if validator is not None:
                self.sequence_validation = validator.result()
                self.global_sequence_validation = validator.global_result()
            self._verified = True
            self._count = count
        finally:
            if validator is not None:
                validator.close()

    def __len__(self) -> int:
        if self._count is None:
            self._count = sum(1 for _ in self)
        return self._count


def load_action_evaluator_context_records(session_root: Path):
    """Return a replayable SQLite stream, with a legacy JSONL fallback."""
    sqlite_path = session_root / "viewer_session.sqlite3"
    if sqlite_path.is_file():
        return _ReplayableSQLiteEvaluatorContextRecords(sqlite_path)
    manifest_path = session_root / "decision_context.manifest.json"
    if not manifest_path.is_file():
        return []
    return _ReplayableEvaluatorContextRecords(manifest_path)



CANONICAL_QUALITY_REPORT_NAMES = (
    "audit_sessao_integrado.md",
    "audit_action_evaluator_por_decisao.md",
    "audit_comparacao_contextual_ppo_evaluator.md",
    "audit_reconciliacao_metricas.md",
    "audit_resultado_sessao.md",
    "audit_proveniencia_treinamento.md",
    "audit_performance.md",
    "audit_strategic_planner.md",
    "audit_economia.md",
    "audit_direcao_pivot.md",
    "audit_composition_intelligence.md",
    "audit_eventos_sessao.md",
    "audit_contexto_ia.md",
    "audit_trilha_decisao_ppo.md",
    "audit_ouro_excedente_ppo.md",
    "audit_planner_controller_cobertura.md",
    "audit_cobertura_artefatos.md",
)


def preserve_canonical_quality_reports(
    quality_documents: dict[str, str], source_documents: dict[str, str]
) -> dict[str, str]:
    """Keep canonical reports independently available beside consolidated chapters."""
    quality_documents.update({
        name: source_documents[name]
        for name in CANONICAL_QUALITY_REPORT_NAMES
        if isinstance(source_documents.get(name), str)
    })
    return quality_documents


def build_consolidated_quality_audit(
    documents: dict[str, str], *, max_chapter_chars: int = 500_000
) -> dict[str, str]:
    """Create one navigable game-quality audit without dropping source evidence."""
    import re

    excluded = {
        "audit_composition_vs_ppo.md", "audit_integrado.md",
        "audit_divergencias.md", "audit_report.md", "audit_report_completo.md",
    }
    sources = [
        (name, body) for name, body in sorted(documents.items())
        if name not in excluded and name != "audit_qualidade_partida.md"
        and isinstance(body, str) and body.strip()
    ]
    chapters: dict[str, str] = {}
    index_lines = [
        "# Auditoria de qualidade da partida",
        "",
        "Relatório principal consolidado. Os capítulos abaixo preservam integralmente "
        "o conteúdo dos relatórios de origem; nenhum dado é resumido ou descartado.",
        "",
        "## Fontes canônicas para comparação por decisão",
        "",
        "- [Índice integrado da sessão](audit_sessao_integrado.md): identidade, produtores e comparação observacional PPO.",
        "- [Action Evaluator por decisão PPO](audit_action_evaluator_por_decisao.md): baseline/contextual separados da comparação PPO/contextual e cobertura de candidatos.",
        "- [Comparação contextual PPO × Evaluator](audit_comparacao_contextual_ppo_evaluator.md): alinhamento de estado, conjuntos de ações legais, divergências e resultados ex-post sem causalidade.",
        "- [Reconciliação de métricas](audit_reconciliacao_metricas.md): escopo de sequências, pareamento, identidades e disponibilidade do Evaluator.",
        "- [Resultado final da sessão](audit_resultado_sessao.md): último snapshot por jogador, eliminação, HP, colocação e alive_player_ids.",
        "- [Proveniência do treinamento](audit_proveniencia_treinamento.md): checkpoint, manifests e identidade Git da origem.",
        "- [Performance da auditoria](audit_performance.md): duração, throughput, entradas e pico de memória por etapa.",
        "- [Strategic Planner por decisão](audit_strategic_planner.md): payload nativo e correlação por identidade do jogador.",
        "- [Economic Controller por decisão](audit_economia.md): postura, evidência e execução nativa.",
        "",
        "Os capítulos históricos preservam análises agregadas e diagnósticos anteriores. Quando houver diferença de métricas, os relatórios canônicos por decisão e seus contratos de identidade prevalecem; contagens legadas não devem ser somadas nem tratadas como comparação ação-a-ação.",
        "",
        "## Índice",
        "",
    ]
    chapter_number = 0
    for source_name, body in sources:
        boundaries = [match.start() for match in re.finditer(r"(?m)^#{1,6}\s+", body)]
        if not boundaries:
            blocks = [body]
        else:
            blocks = ([body[:boundaries[0]]] if boundaries[0] else []) + [
                body[start:end]
                for start, end in zip(boundaries, boundaries[1:] + [len(body)])
            ]
        source_parts = []
        current = ""
        for block in blocks:
            if current and len(current) + len(block) > max_chapter_chars:
                source_parts.append(current)
                current = ""
            if not current and len(block) > max_chapter_chars:
                source_parts.append(block)
            else:
                current += block
        if current:
            source_parts.append(current)
        for part_index, part in enumerate(source_parts, 1):
            chapter_number += 1
            filename = f"audit_qualidade_partida_capitulo_{chapter_number:03d}.md"
            title = source_name.removesuffix(".md").replace("_", " ").title()
            part_label = f" — parte {part_index}" if len(source_parts) > 1 else ""
            chapters[filename] = (
                f"<!-- source: {source_name}; part: {part_index}/{len(source_parts)} -->\n"
                + part
            )
            index_lines.append(f"- [{title}{part_label}]({filename})")
    index_lines.extend([
        "",
        "## Integridade e escopo",
        "",
        f"- Relatórios de origem incorporados: {len(sources)}.",
        f"- Capítulos gerados: {chapter_number}.",
        "- Comparações legadas entre evaluators e PPO não são apresentadas como auditoria principal.",
        "- Índices diagnósticos estruturados permanecem no JSON interno da auditoria.",
        "- Cada capítulo preserva o texto-fonte integralmente; se uma seção indivisível exceder o limite-alvo, ela não é truncada.",
        "",
    ])
    chapters["audit_qualidade_partida.md"] = "\n".join(index_lines)
    return chapters


def finalize_markdown_documents(
    markdown_dir: Path,
    documents: dict[str, str],
    *,
    prune_stale: bool = True,
) -> list[str]:
    """Persist split reports and all other outputs before deleting old monoliths."""
    originals = {}
    for source_name, prefix in (
        ("audit_report_geral.md", "audit_report_geral_parte_"),
        ("audit_acoes.md", "audit_acoes_parte_"),
    ):
        if source_name in documents:
            originals[source_name] = documents.pop(source_name)
            for index, part in enumerate(split_markdown_into_three_parts(originals[source_name]), 1):
                documents[f"{prefix}{index}.md"] = part

    for index_name in ("audit_report.md", "audit_report_completo.md"):
        if index_name in documents:
            text = documents[index_name]
            text = text.replace(
                "- [Resumo geral](audit_report_geral.md)",
                "- [Resumo geral — parte 1](audit_report_geral_parte_1.md)\n"
                "- [Resumo geral — parte 2](audit_report_geral_parte_2.md)\n"
                "- [Resumo geral — parte 3](audit_report_geral_parte_3.md)",
            )
            text = text.replace(
                "- [Action Evaluator](audit_acoes.md)",
                "- [Action Evaluator — parte 1](audit_acoes_parte_1.md)\n"
                "- [Action Evaluator — parte 2](audit_acoes_parte_2.md)\n"
                "- [Action Evaluator — parte 3](audit_acoes_parte_3.md)",
            )
            documents[index_name] = text

    markdown_dir.mkdir(parents=True, exist_ok=True)
    pending = []
    try:
        for filename, body in documents.items():
            temporary = markdown_dir / (filename + ".tmp")
            temporary.write_text(body, encoding="utf-8")
            pending.append((temporary, markdown_dir / filename))
        for temporary, destination in pending:
            temporary.replace(destination)
    except Exception:
        for temporary, _ in pending:
            temporary.unlink(missing_ok=True)
        raise

    # Delete legacy files only after every report and all six parts were persisted.
    for source_name in originals:
        (markdown_dir / source_name).unlink(missing_ok=True)

    # Remove stale Markdown from previous generations so the manifest describes
    # exactly the published bundle (and never includes internal JSON/SQLite).
    if prune_stale:
        expected = set(documents)
        for existing in markdown_dir.rglob("*.md"):
            relative = existing.relative_to(markdown_dir).as_posix()
            if relative != "audit_bundle_manifest.md" and relative not in expected:
                existing.unlink()

    # The manifest covers the complete published directory, including reports
    # written by an earlier persistence stage (for example audit_performance).
    manifest_rows = []
    published_markdown = sorted(
        path for path in markdown_dir.rglob("*.md")
        if path != markdown_dir / "audit_bundle_manifest.md"
    )
    for path in published_markdown:
        filename = path.relative_to(markdown_dir).as_posix()
        canonical = path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
        manifest_rows.append(
            f"| {filename} | {len(canonical)} | {hashlib.sha256(canonical).hexdigest()} |"
        )
    manifest = "\n".join([
        "# Viewer audit bundle manifest",
        "",
        "Canonical UTF-8/LF sizes and SHA-256 digests for every Markdown deliverable.",
        "",
        "| File | Canonical bytes | SHA-256 |",
        "|---|---:|---|",
        *manifest_rows,
        "",
    ])
    manifest_path = markdown_dir / "audit_bundle_manifest.md"
    temporary_manifest = markdown_dir / "audit_bundle_manifest.md.tmp"
    temporary_manifest.write_text(manifest, encoding="utf-8", newline="\n")
    temporary_manifest.replace(manifest_path)
    return sorted([*documents, "audit_bundle_manifest.md"])



def _write_json_report(path: Path, document: dict) -> None:
    """Publish a complete JSON report atomically, streaming disk-backed arrays."""
    try:
        from viewer.audit_runtime import AuditCheckpointStore
    except ImportError:
        from audit_runtime import AuditCheckpointStore
    AuditCheckpointStore._atomic_write_json(path, document)

def _run_main() -> int:
    # Markdown reports may contain Unicode symbols (for example Δ). The
    # Windows default console encoding can be CP1252, so never let printing
    # the already-written report turn a successful audit into exit code 1.
    stdout_reconfigure = getattr(sys.stdout, "reconfigure", None)
    if callable(stdout_reconfigure):
        try:
            stdout_reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            # Captured or redirected streams may not support reconfiguration.
            pass
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", type=Path, help="pasta da sessão ou arquivo player log")
    parser.add_argument("--out-dir", type=Path, help="diretório temporário dos dados estruturados e relatórios internos; padrão: <entrada>/audit")
    parser.add_argument("--markdown-dir", type=Path, help="diretório dos artefatos Markdown; útil para manter JSON intermediário fora da sessão")
    parser.add_argument("--loop-window", type=int, default=8, help="janela para repetição de posição (mínimo 4)")
    parser.add_argument("--comp-window", type=int, default=8, help="janela para instabilidade de composição (mínimo 3)")
    parser.add_argument("--strict", action="store_true", help="retorna código 1 se houver CRITICAL/HIGH")
    parser.add_argument(
        "--excess-gold-session", type=Path, action="append", default=[],
        help="sessão adicional ou viewer_session.sqlite3 para agregar partidas na auditoria de ouro; pode repetir",
    )
    parser.add_argument(
        "--checkpoint-dir", type=Path,
        help="diretório de checkpoints retomáveis; padrão: <out-dir>/.checkpoints",
    )
    parser.add_argument(
        "--max-memory-mb", type=int, default=None,
        help="limite opcional de pico de RSS em MiB; ao exceder, a auditoria aborta sem publicar relatório completo",
    )
    parser.add_argument(
        "--verify-checkpoint-provenance", action="store_true",
        help="recalcula o SHA-256 do checkpoint referenciado pela sessão (leitura integral opcional)",
    )
    args = parser.parse_args()

    # Fail before expensive parsing/aggregation if a required semantic dependency
    # is missing. The module is cached and reused by the end-to-end trace stage.
    from viewer.decision_trace_audit import (
        build_end_to_end_decision_trace,
        format_end_to_end_decision_trace,
    )
    if args.loop_window < 4 or args.comp_window < 3:
        parser.error("--loop-window precisa ser >= 4 e --comp-window >= 3")
    if args.max_memory_mb is not None and args.max_memory_mb <= 0:
        parser.error("--max-memory-mb precisa ser maior que zero")
    source = args.input
    try:
        tft_files, json_files, session_root = discover_session_inputs(source)
    except ValueError as exc:
        parser.error(str(exc))
    if not tft_files and not json_files:
        parser.error(f"nenhum player_*_log.tft ou player_*_log.json encontrado em: {source}")
    default_out = session_root / ".audit_internal"
    try:
        from viewer.partitioned_artifacts import (
            DiskBackedJsonEntries, close_all_temporary_audit_stores,
        )
    except ImportError:
        from partitioned_artifacts import (
            DiskBackedJsonEntries, close_all_temporary_audit_stores,
        )

    def ensure_disk_backed_timelines(target_report: dict) -> None:
        for timeline_name in ("decision_timeline", "round_outcome_timeline", "text_decision_timeline"):
            if timeline_name == "text_decision_timeline" and timeline_name not in target_report:
                continue
            current = target_report.get(timeline_name)
            if isinstance(current, DiskBackedJsonEntries):
                continue
            disk_backed = DiskBackedJsonEntries()
            disk_backed.extend(current or ())
            target_report[timeline_name] = disk_backed

    report = {"source": str(source), "log_files": [], "players_seen": set(),
              "purchase_sequence_metrics": {}, "economic_action_metrics": {},
              "composition_direction_metrics": {},
              "strategic_planner_metrics": {},
              "board_quality_metrics": {},
              "team_progression_metrics": {},
              "decision_audit_metrics": {}, "decision_timeline": DiskBackedJsonEntries(), "round_outcome_timeline": DiskBackedJsonEntries(),
              "entries_read": 0, "diagnostics_missing": 0,
              "issues": DiskBackedJsonEntries(), "notes": [],
              "mask_note_added": False,
              "input_inventory": {
                  "text_logs_discovered": len(tft_files),
                  "structured_sidecars_discovered": len(json_files),
                  "metadata_manifest_found": (session_root / "viewer_session.sqlite3").is_file() or (session_root / "metadata.json").is_file(),
              }}
    metadata_path = session_root / "metadata.json"
    sqlite_metadata_path = session_root / "viewer_session.sqlite3"
    raw_metadata = None
    if sqlite_metadata_path.is_file():
        from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader
        with ViewerSQLiteAuditReader(sqlite_metadata_path) as metadata_reader:
            raw_metadata = dict(metadata_reader.session_metadata)
        metadata_stat = sqlite_metadata_path.stat()
        _SQLITE_INTEGRITY_VERIFICATION_CACHE[str(sqlite_metadata_path.resolve())] = (
            int(metadata_stat.st_size), int(metadata_stat.st_mtime_ns),
            int(metadata_stat.st_ctime_ns),
        )
    elif metadata_path.is_file():
        # Historical sessions only: new Viewer sessions keep metadata in SQLite.
        try:
            raw_metadata = json.loads(metadata_path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            report.setdefault("notes", []).append("metadata.json legado indisponível ou inválido.")
    if isinstance(raw_metadata, dict):
        report["session_metadata"] = {
            key: raw_metadata.get(key) for key in (
                "match_id", "seed", "engine", "deterministic", "created_at",
                "checkpoint_sha256", "checkpoint_path", "policy_class", "observation_dim",
                "observation_carrier_dim", "observation_carrier_shape",
                "checkpoint_observation_carrier_dim", "observation_carrier_dimension_status",
                "policy_input_dimensions_verified", "policy_input_dimensions",
                "policy_input_dimensions_source", "action_dims", "log_format", "termination_status",
                "termination_reason", "termination_timestamp", "last_round",
                "last_stage", "last_step", "alive_player_ids",
            ) if raw_metadata.get(key) is not None
        }
        report["session_metadata"].update(
            _resolve_policy_input_dimensions_from_checkpoint(report["session_metadata"])
        )
    elif not sqlite_metadata_path.is_file() and not metadata_path.is_file():
        report.setdefault("notes", []).append(
            "Metadados de sessão ausentes: SQLite e metadata.json legado não encontrados."
        )
    try:
        from viewer.audit_training_provenance import (
            audit_training_provenance,
            format_training_provenance,
        )
    except ImportError:
        from audit_training_provenance import (
            audit_training_provenance,
            format_training_provenance,
        )
    repository_root = Path(__file__).resolve().parents[1]
    training_provenance = audit_training_provenance(
        report.get("session_metadata"),
        repository_root=repository_root,
        session_root=session_root,
        verify_checkpoint_hash=args.verify_checkpoint_provenance,
    )
    report["training_provenance"] = training_provenance
    if training_provenance.get("status") == "invalid":
        add_issue(
            report, "HIGH", "TRAINING_PROVENANCE_INVALID", "Sessão", "?",
            None,
            "A cadeia de proveniência do checkpoint/run manifest contém referências ou hashes inválidos.",
            training_provenance,
        )
    elif training_provenance.get("status") in {
        "checkpoint_present_manifest_not_found", "ambiguous_artifact_manifest", "partial"
    }:
        add_issue(
            report, "MEDIUM", "TRAINING_PROVENANCE_INCOMPLETE", "Sessão", "?",
            None,
            "A proveniência do checkpoint não pôde ser confirmada integralmente; consulte o relatório específico.",
            training_provenance,
        )
    try:
        from viewer.audit_runtime import (
            AuditCheckpointStore, AuditResourceMonitor, artifact_checkpoint_inputs,
            format_audit_resource_metrics_markdown,
        )
    except ImportError:
        from audit_runtime import (
            AuditCheckpointStore, AuditResourceMonitor, artifact_checkpoint_inputs,
            format_audit_resource_metrics_markdown,
        )
    memory_budget_bytes = (
        args.max_memory_mb * 1024 * 1024 if args.max_memory_mb is not None else None
    )
    resource_monitor = AuditResourceMonitor(
        max_memory_bytes=memory_budget_bytes,
        telemetry_path=(args.out_dir or default_out) / "audit_resource_metrics.json",
    )
    checkpoint_store = AuditCheckpointStore(
        args.checkpoint_dir or ((args.out_dir or default_out) / ".checkpoints"),
        enabled=not (session_root / "viewer_session.sqlite3").is_file(),
    )
    repository_root = Path(__file__).resolve().parents[1]
    audit_code_inputs = [
        Path(__file__).resolve(),
        repository_root / "viewer" / "partitioned_artifacts.py",
        repository_root / "viewer" / "audit_runtime.py",
        repository_root / "viewer" / "integrated_audit.py",
        repository_root / "viewer" / "contextual_ppo_evaluator_audit.py",
        repository_root / "viewer" / "audit_metric_reconciliation.py",
        repository_root / "viewer" / "session_result_reconciliation.py",
        repository_root / "viewer" / "audit_training_provenance.py",
        repository_root / "viewer" / "composition_diagnostics.py",
        repository_root / "viewer" / "planner_controller_audit.py",
        repository_root / "viewer" / "strategic_direction_pivot_audit.py",
    ]
    audit_code_inputs = [path for path in audit_code_inputs if path.is_file()]
    player_input_paths = list(audit_code_inputs)
    for artifact_path in [*tft_files, *json_files]:
        player_input_paths.extend(artifact_checkpoint_inputs(artifact_path))
    metadata_checkpoint_path = session_root / "metadata.json"
    if metadata_checkpoint_path.is_file():
        player_input_paths.append(metadata_checkpoint_path)
    player_checkpoint_stage = f"player_logs_v4_loop{args.loop_window}_comp{args.comp_window}"
    player_incremental_stage = f"player_logs_incremental_v4_loop{args.loop_window}_comp{args.comp_window}_latest"
    player_timeline_factories = {
        ("decision_timeline",): DiskBackedJsonEntries,
        ("round_outcome_timeline",): DiskBackedJsonEntries,
        ("text_decision_timeline",): DiskBackedJsonEntries,
        ("issues",): DiskBackedJsonEntries,
    }
    for field in ("gold_observations", "rounds", "composition_change_events"):
        player_timeline_factories[("text_log_metrics", "*", field)] = DiskBackedJsonEntries
    for field in ("purchase_records", "sale_review_records", "sale_potential_records"):
        player_timeline_factories[("purchase_sequence_metrics", "*", field)] = DiskBackedJsonEntries
    for field in ("xp_purchase_records", "review_windows"):
        player_timeline_factories[("xp_stabilization_metrics", "*", field)] = DiskBackedJsonEntries
    player_timeline_factories[
        ("team_progression_metrics", "*", "purchase_records")
    ] = DiskBackedJsonEntries
    integrated_checkpoint_stage = f"integrated_correlation_v2_loop{args.loop_window}_comp{args.comp_window}"
    player_checkpoint_hit = False
    standalone_json_files = [
        path for path in json_files
        if not any(_player_log_key(tft) == _player_log_key(path) for tft in tft_files)
    ]
    player_unit_count = len(tft_files) + len(standalone_json_files)

    def save_player_progress(completed_players: int) -> None:
        snapshot = dict(report)
        snapshot["players_seen"] = sorted(report.get("players_seen", set()))
        snapshot["_audit_resume_player_index"] = completed_players
        checkpoint_store.save_json(
            player_incremental_stage, player_input_paths, snapshot
        )
        resource_monitor.progress(
            player_stage, report.get("entries_read", 0)
        )

    with resource_monitor.measure("player_logs", player_input_paths) as player_stage:
        cached_player_report = checkpoint_store.load_json(
            player_checkpoint_stage,
            player_input_paths,
            disk_backed_arrays=player_timeline_factories,
        )
        resume_after = 0
        if cached_player_report is not None:
            report.clear()
            report.update(cached_player_report)
            report["players_seen"] = set(report.get("players_seen", []))
            ensure_disk_backed_timelines(report)
            player_checkpoint_hit = True
        else:
            # The latest completed player is atomically checkpointed. Its
            # fingerprint covers the complete source set, so any changed input
            # invalidates the snapshot instead of mixing source generations.
            partial = checkpoint_store.load_json(
                player_incremental_stage,
                player_input_paths,
                disk_backed_arrays=player_timeline_factories,
            )
            if partial is not None:
                resume_after = int(partial.pop("_audit_resume_player_index", 0))
                report.clear()
                report.update(partial)
                report["players_seen"] = set(report.get("players_seen", []))
                ensure_disk_backed_timelines(report)
                resource_monitor.progress(
                    player_stage, report.get("entries_read", 0)
                )
            audit_session_inputs(
                tft_files,
                json_files,
                report,
                args.loop_window,
                args.comp_window,
                start_after=resume_after,
                on_player_complete=save_player_progress,
            )
        player_stage["checkpoint_hit"] = player_checkpoint_hit
        player_stage["resumed_after_player"] = resume_after
        player_stage["records_processed"] = report.get("entries_read", 0)
        player_stage["checkpoint_fingerprint_stats"] = checkpoint_store.fingerprint_stats()
        player_stage["file_profiles"] = report.get("player_log_profile", [])
    if not player_checkpoint_hit:
        checkpoint_report = dict(report)
        checkpoint_report["players_seen"] = sorted(report.get("players_seen", set()))
        checkpoint_store.save_json(player_checkpoint_stage, player_input_paths, checkpoint_report)
    with resource_monitor.measure("issue_deduplication") as issue_stage:
        unique_issues, issue_summary, issue_records_processed = deduplicate_issues_disk_backed(
            report["issues"],
            progress_callback=lambda count: resource_monitor.progress(issue_stage, count),
        )
        issue_stage["records_processed"] = issue_records_processed
    report["issues"].close()
    report["issues"] = unique_issues
    report["decision_timeline"].sort_decisions()
    report["players_seen"] = sorted(report["players_seen"], key=lambda x: int(x) if x.isdigit() else 9999)
    report["summary"] = issue_summary
    out_dir = args.out_dir or default_out
    markdown_dir = args.markdown_dir or (session_root / "audit")
    out_dir.mkdir(parents=True, exist_ok=True)
    markdown_dir.mkdir(parents=True, exist_ok=True)

    # Structured data is an internal processing artifact. The Viewer passes a
    # temporary out-dir, so no JSON file is left in the user's session/audit folder.
    general_md = markdown_report(report)
    full_md = markdown_full_report(report)
    evidence_marker = "\n---\n\n## Evidências resumidas dos achados"
    if evidence_marker in full_md:
        evidence_md = "# Evidências detalhadas dos achados" + full_md.split(evidence_marker, 1)[1]
    else:
        evidence_md = "# Evidências detalhadas dos achados\n\nSem evidências adicionais."
    markdown_inputs = dict(report)
    markdown_inputs["_markdown_general"] = general_md
    markdown_inputs["_markdown_evidence"] = evidence_md
    markdown_documents = build_shadow_markdown_reports(markdown_inputs)
    markdown_documents["audit_proveniencia_treinamento.md"] = (
        format_training_provenance(training_provenance)
    )
    # BUY_XP coverage is generated from the same in-memory session reports.
    add_buy_xp_coverage_report(markdown_documents)
    add_hold_baseline_report(markdown_documents)

    # Composition Intelligence is audited in the same invocation and output
    # directory as the other session reports. The JSONL is an input artifact,
    # never rewritten or normalized in place.
    try:
        from viewer.composition_diagnostics import (
            audit_diagnostic_records,
            format_diagnostic_audit,
            ReplayableDiagnosticRecords,
        )
        from viewer.audit_runtime import AuditCheckpointStore, artifact_checkpoint_inputs
    except ImportError:
        from composition_diagnostics import (
            audit_diagnostic_records,
            format_diagnostic_audit,
            ReplayableDiagnosticRecords,
        )
        from audit_runtime import AuditCheckpointStore, artifact_checkpoint_inputs

    diagnostics_path = session_root / "composition_diagnostics.jsonl"
    sqlite_path = session_root / "viewer_session.sqlite3"
    use_sqlite_composition = sqlite_path.is_file()
    composition_source = sqlite_path if use_sqlite_composition else diagnostics_path
    composition_checkpoint_inputs = [
        *artifact_checkpoint_inputs(composition_source),
        *audit_code_inputs,
    ]
    composition_stage = resource_monitor.start("composition_diagnostics", composition_checkpoint_inputs)
    composition_stage["checkpoint_dir"] = str(checkpoint_store.root)
    if use_sqlite_composition or diagnostics_path.is_file():
        composition_records = (
            _ReplayableSQLiteTableRecords(sqlite_path, "iter_composition_diagnostics")
            if use_sqlite_composition else ReplayableDiagnosticRecords(diagnostics_path)
        )
        cached_composition_report = checkpoint_store.load_json(
            "composition_diagnostics", composition_checkpoint_inputs
        )
        if cached_composition_report is not None:
            composition_report = cached_composition_report
            composition_errors = list(composition_report.get("parse_errors", []))
            composition_stage["checkpoint_hit"] = True
        else:
            composition_errors = composition_records.errors
            composition_report = audit_diagnostic_records(composition_records, composition_errors)
            checkpoint_store.save_json(
                "composition_diagnostics", composition_checkpoint_inputs, composition_report
            )
            composition_stage["checkpoint_hit"] = False
    else:
        composition_records = ()
        composition_errors = [
            ("SQLite sem registros de composition_diagnostics." if use_sqlite_composition else "Arquivo composition_diagnostics.jsonl não encontrado na pasta da sessão.")
        ]
        composition_report = audit_diagnostic_records(composition_records, composition_errors)
        composition_stage["checkpoint_hit"] = False
    resource_monitor.finish(composition_stage, records_processed=composition_report["record_count"])
    markdown_documents["audit_composition_intelligence.md"] = (
        format_diagnostic_audit(composition_records, composition_report) + "\n"
    )
    # Legacy Composition-vs-PPO comparison is intentionally not emitted as a
    # primary report. Raw diagnostic records remain available for correlation.
    report["composition_intelligence_metrics"] = {
        "source_file": str(composition_source),
        "source_found": use_sqlite_composition or diagnostics_path.is_file(),
        "snapshots": composition_report["record_count"],
        "unique_reviews": composition_report["unique_review_count"],
        "unique_unit_intentions": composition_report["unique_intent_count"],
        "parse_errors": composition_report["parse_errors"],
    }

    # Unified strategic direction/pivot stream is optional until its runtime
    # producer is wired. Always emit the audit so missing instrumentation is
    # visible rather than silently inferred from legacy PPO/composition fields.
    try:
        from viewer.strategic_direction_pivot_audit import (
            audit_direction_pivot_records,
            format_direction_pivot_audit,
            iter_direction_pivot_jsonl,
        )
    except ImportError:
        from strategic_direction_pivot_audit import (
            audit_direction_pivot_records,
            format_direction_pivot_audit,
            iter_direction_pivot_jsonl,
        )

    strategic_cycle_path = session_root / "strategic_direction_pivot.jsonl"
    sqlite_path = session_root / "viewer_session.sqlite3"
    use_sqlite_pivots = sqlite_path.is_file()
    strategic_source = sqlite_path if use_sqlite_pivots else strategic_cycle_path
    strategic_checkpoint_inputs = [
        *artifact_checkpoint_inputs(strategic_source),
        *audit_code_inputs,
    ]
    strategic_stage = resource_monitor.start("strategic_direction_pivot", strategic_checkpoint_inputs)
    if use_sqlite_pivots or strategic_cycle_path.is_file():
        cached_strategic_report = checkpoint_store.load_json(
            "strategic_direction_pivot", strategic_checkpoint_inputs
        )
        if cached_strategic_report is not None:
            strategic_cycle_report = cached_strategic_report
            strategic_cycle_errors = list(strategic_cycle_report.get("parse_errors", []))
            strategic_stage["checkpoint_hit"] = True
        else:
            strategic_cycle_errors = []
            strategic_cycle_records = (
                _ReplayableSQLiteTableRecords(sqlite_path, "iter_strategic_pivots")
                if use_sqlite_pivots else
                iter_direction_pivot_jsonl(strategic_cycle_path, strategic_cycle_errors)
            )
            strategic_cycle_report = audit_direction_pivot_records(
                strategic_cycle_records, strategic_cycle_errors
            )
            checkpoint_store.save_json(
                "strategic_direction_pivot", strategic_checkpoint_inputs, strategic_cycle_report
            )
            strategic_stage["checkpoint_hit"] = False
    else:
        strategic_cycle_errors = [
            "Arquivo strategic_direction_pivot.jsonl não encontrado na pasta da sessão."
        ]
        strategic_cycle_report = audit_direction_pivot_records((), strategic_cycle_errors)
        strategic_stage["checkpoint_hit"] = False
    resource_monitor.finish(strategic_stage, records_processed=strategic_cycle_report["record_count"])
    markdown_documents["audit_direcao_pivot.md"] = (
        format_direction_pivot_audit(
            strategic_cycle_report, source_found=(use_sqlite_pivots or strategic_cycle_path.is_file())
        ) + "\n"
    )
    report["strategic_direction_pivot_metrics"] = {
        "source_file": str(strategic_source),
        "source_found": use_sqlite_pivots or strategic_cycle_path.is_file(),
        "data_status": strategic_cycle_report["data_status"],
        "snapshots": strategic_cycle_report["record_count"],
        "phase_counts": strategic_cycle_report["phase_counts"],
        "pivot_status_counts": strategic_cycle_report["pivot_status_counts"],
        "carry_gate_counts": strategic_cycle_report["carry_gate_counts"],
        "missing_data_counts": strategic_cycle_report["missing_data_counts"],
        "conflict_count": strategic_cycle_report["conflict_count"],
        "duplicate_sequences": strategic_cycle_report["duplicate_sequences"],
        "parse_errors": strategic_cycle_report["parse_errors"],
    }
    if not (use_sqlite_pivots or strategic_cycle_path.is_file()):
        report.setdefault("notes", []).append(
            "A sessão não contém eventos strategic_direction_pivot no SQLite nem strategic_direction_pivot.jsonl; "
            "a auditoria final foi gerada, mas os eventos da máquina unificada "
            "ainda não são produzidos pelo runtime desta sessão."
        )

    # One offline correlation index joins the two generations without invoking
    # planners, rewriting source logs, or treating correlation as causality.
    try:
        from viewer.integrated_audit import (
            _DiskBackedAuditGroups,
            build_integrated_audit_index,
            reconcile_integrated_evaluator_comparisons,
            build_action_evaluator_decision_audit,
            format_integrated_audit_markdown,
            format_action_evaluator_decision_audit,
            build_economic_controller_decision_audit,
            format_economic_controller_decision_audit,
            build_strategic_planner_decision_audit,
            format_strategic_planner_decision_audit,
        )
    except ImportError:
        from integrated_audit import (
            _DiskBackedAuditGroups,
            build_integrated_audit_index,
            reconcile_integrated_evaluator_comparisons,
            build_action_evaluator_decision_audit,
            format_integrated_audit_markdown,
            format_action_evaluator_decision_audit,
            build_economic_controller_decision_audit,
            format_economic_controller_decision_audit,
            build_strategic_planner_decision_audit,
            format_strategic_planner_decision_audit,
        )
    try:
        from viewer.contextual_ppo_evaluator_audit import (
            build_contextual_ppo_evaluator_audit,
            format_contextual_ppo_evaluator_audit,
        )
    except ImportError:
        from contextual_ppo_evaluator_audit import (
            build_contextual_ppo_evaluator_audit,
            format_contextual_ppo_evaluator_audit,
        )
    session_match_id = (report.get("session_metadata") or {}).get("match_id")
    context_manifest_path = session_root / "decision_context.manifest.json"
    context_inputs = [
        *artifact_checkpoint_inputs(
            session_root / "decision_context.jsonl", context_manifest_path
        ),
        *audit_code_inputs,
    ]
    integrated_code_inputs = audit_code_inputs
    session_manifest_inputs = [
        path for path in session_root.iterdir()
        if path.is_file()
        and path.suffix.lower() == ".json"
        and path.name not in {
            "audit_report.json", "audit_execution_status.json",
            "audit_resource_metrics.json", "artifact_coverage.json"
        }
    ]
    integrated_checkpoint_inputs = sorted(
        {
            Path(path).resolve()
            for path in (
                *player_input_paths,
                *(path for path in composition_checkpoint_inputs if Path(path).is_file()),
                *(path for path in context_inputs if Path(path).is_file()),
                *session_manifest_inputs,
                *(path for path in integrated_code_inputs if path.is_file()),
            )
        },
        key=str,
    )
    integrated_checkpoint_hit = False
    with resource_monitor.measure(
        "integrated_correlation", integrated_checkpoint_inputs
    ) as integrated_stage:
        integrated_index = checkpoint_store.load_json(
            integrated_checkpoint_stage,
            integrated_checkpoint_inputs,
            disk_backed_arrays={("groups",): _DiskBackedAuditGroups},
        )
        if integrated_index is None:
            integrated_index = build_integrated_audit_index(
                report.get("decision_timeline", []),
                report.get("round_outcome_timeline", []),
                composition_records,
                composition_errors,
                match_id=session_match_id,
                session_metadata=report.get("session_metadata"),
                progress_callback=lambda count: resource_monitor.progress(
                    integrated_stage, count
                ),
                checkpoint_dir=checkpoint_store.root / "integrated-correlation",
                checkpoint_inputs=integrated_checkpoint_inputs,
            )
        else:
            integrated_checkpoint_hit = True
            cached_groups = integrated_index.get("groups")
            if isinstance(cached_groups, list):
                integrated_index["groups"] = _DiskBackedAuditGroups.from_records(
                    cached_groups
                )
        integrated_stage["checkpoint_hit"] = integrated_checkpoint_hit
        if integrated_checkpoint_hit:
            resource_monitor.progress(
                integrated_stage,
                integrated_index.get("records_processed", 0),
            )
        integrated_stage["records_processed"] = integrated_stage["progress_records"]
    if not integrated_checkpoint_hit:
        checkpoint_store.save_json(
            integrated_checkpoint_stage, integrated_checkpoint_inputs, integrated_index
        )
    report["integrated_audit_index"] = integrated_index
    markdown_documents["audit_sessao_integrado.md"] = format_integrated_audit_markdown(integrated_index)
    report["integrated_audit_metrics"] = {
        "schema_version": integrated_index["schema_version"],
        "group_count": integrated_index["group_count"],
        "players": integrated_index["players"],
        "missing_producers": integrated_index["missing_producers"],
        "composition_envelope_missing_count": integrated_index["composition_envelope_missing_count"],
        "bridge_identity_mismatch_count": integrated_index["bridge_identity_mismatch_count"],
        "composition_duplicate_count": integrated_index["composition_duplicate_count"],
        "player_log_duplicate_count": integrated_index["player_log_duplicate_count"],
        "player_sequence_conflict_count": integrated_index["player_sequence_conflict_count"],
        "composition_sequence_conflict_count": integrated_index["composition_sequence_conflict_count"],
        "out_of_order_sequence_count": integrated_index["out_of_order_sequence_count"],
        "sequence_gap_count": sum(item["count"] for item in integrated_index["sequence_gaps"]),
        "evaluator_comparison_count": integrated_index["evaluator_comparison_count"],
        "evaluator_divergence_count": integrated_index["evaluator_divergence_count"],
        "legacy_schema_count": integrated_index["legacy_schema_count"],
        "incompatible_schema_count": integrated_index["incompatible_schema_count"],
        "recommendation_vs_ppo": integrated_index["recommendation_vs_ppo"],
    }
    # The consolidated report now includes the exact per-decision evaluator
    # comparison and reconciliation; the index remains in structured JSON too.

    context_stage = resource_monitor.start("decision_context_audit", context_inputs)
    cached_context_audit = checkpoint_store.load_json("decision_context_audit", context_inputs)
    if cached_context_audit is not None:
        context_audit = (
            cached_context_audit.get("metrics", {}),
            cached_context_audit.get("markdown", ""),
        )
        context_stage["checkpoint_hit"] = True
    else:
        context_audit = build_decision_context_audit(session_root)
        context_stage["checkpoint_hit"] = False
        if context_audit is not None:
            checkpoint_store.save_json(
                "decision_context_audit",
                context_inputs,
                {"metrics": context_audit[0], "markdown": context_audit[1]},
            )
    resource_monitor.finish(
        context_stage,
        records_processed=(context_audit[0].get("record_count", 0) if context_audit else 0),
    )
    if context_audit is not None:
        context_metrics, context_markdown = context_audit
        report["decision_context_metrics"] = context_metrics
        markdown_documents["audit_contexto_ia.md"] = context_markdown
    else:
        report.setdefault("notes", []).append(
            "A sessão não contém decision_context.manifest.json; contexto exato da inferência indisponível."
        )

    session_event_audit = build_sqlite_session_events_audit(session_root)
    if session_event_audit is not None:
        session_event_metrics, session_event_markdown = session_event_audit
        report["session_event_metrics"] = session_event_metrics
        markdown_documents["audit_eventos_sessao.md"] = session_event_markdown
        for failure in session_event_metrics["persistence_error_samples"]:
            add_issue(
                report, "HIGH", "VIEWER_PERSISTENCE_ERROR", "Sessão", "?",
                failure.get("source_sequence"),
                "O Viewer registrou falha ao persistir evidência estruturada.",
                failure,
            )

    checkpoint_match_key = re.sub(
        r"[^A-Za-z0-9_.-]+", "_", str(session_match_id or "unknown")
    )[:64]
    evaluator_checkpoint_stage = f"action_evaluator_decisions_v2_{checkpoint_match_key}"
    evaluator_checkpoint_inputs = [
        *player_input_paths,
        *(path for path in context_inputs if Path(path).is_file()),
    ]
    evaluator_context_records = load_action_evaluator_context_records(session_root)
    with resource_monitor.measure(
        "action_evaluator_decisions", evaluator_checkpoint_inputs
    ) as evaluator_stage:
        evaluator_decision_audit = checkpoint_store.load_json(
            evaluator_checkpoint_stage,
            evaluator_checkpoint_inputs,
            disk_backed_arrays={("records",): DiskBackedJsonEntries},
        )
        if evaluator_decision_audit is None:
            evaluator_decision_audit = build_action_evaluator_decision_audit(
                evaluator_context_records,
                report.get("decision_timeline", []),
                match_id=session_match_id,
                progress_callback=lambda count: resource_monitor.progress(
                    evaluator_stage, count
                ),
            )
            checkpoint_store.save_json(
                evaluator_checkpoint_stage,
                evaluator_checkpoint_inputs,
                evaluator_decision_audit,
            )
            evaluator_stage["checkpoint_hit"] = False
        else:
            evaluator_stage["checkpoint_hit"] = True
        evaluator_stage["records_processed"] = evaluator_decision_audit.get(
            "decision_context_count", 0
        )
        if evaluator_stage["checkpoint_hit"]:
            resource_monitor.progress(
                evaluator_stage, evaluator_stage["records_processed"]
            )
    report["action_evaluator_decision_audit"] = evaluator_decision_audit
    report["action_evaluator_decision_metrics"] = {
        "schema_version": evaluator_decision_audit["schema_version"],
        "decision_context_count": evaluator_decision_audit["decision_context_count"],
        "ppo_action_count": evaluator_decision_audit["ppo_action_count"],
        "total_action_event_count": evaluator_decision_audit["total_action_event_count"],
        "coverage": evaluator_decision_audit["coverage"],
        "matched_action_count": evaluator_decision_audit["matched_action_count"],
        "native_v2_matched_action_count": evaluator_decision_audit["native_v2_matched_action_count"],
        "legacy_matched_action_count": evaluator_decision_audit["legacy_matched_action_count"],
        "evaluator_status_counts": evaluator_decision_audit["evaluator_status_counts"],
        "evaluator_reason_counts": evaluator_decision_audit["evaluator_reason_counts"],
        "reconciliation": evaluator_decision_audit["reconciliation"],
        "identity_mismatch_count": evaluator_decision_audit["identity_mismatch_count"],
        "inference_without_action_reason_counts": evaluator_decision_audit["inference_without_action_reason_counts"],
        "action_without_context_reason_counts": evaluator_decision_audit["action_without_context_reason_counts"],
    }
    markdown_documents["audit_action_evaluator_por_decisao.md"] = (
        format_action_evaluator_decision_audit(evaluator_decision_audit)
    )
    contextual_ppo_evaluator_audit = build_contextual_ppo_evaluator_audit(
        evaluator_decision_audit
    )
    report["contextual_ppo_evaluator_audit"] = contextual_ppo_evaluator_audit
    report["contextual_ppo_evaluator_metrics"] = {
        "schema_version": contextual_ppo_evaluator_audit["schema_version"],
        "decision_context_count": contextual_ppo_evaluator_audit["decision_context_count"],
        "assessment_counts": contextual_ppo_evaluator_audit["assessment_counts"],
        "evaluator_status_counts": contextual_ppo_evaluator_audit["evaluator_status_counts"],
        "stale_evaluator_context_count": contextual_ppo_evaluator_audit["stale_evaluator_context_count"],
        "alignment_reason_counts": contextual_ppo_evaluator_audit["alignment_reason_counts"],
        "candidate_coverage_by_action": contextual_ppo_evaluator_audit["candidate_coverage_by_action"],
        "candidate_coverage_reason_counts": contextual_ppo_evaluator_audit["candidate_coverage_reason_counts"],
    }
    markdown_documents["audit_comparacao_contextual_ppo_evaluator.md"] = (
        format_contextual_ppo_evaluator_audit(contextual_ppo_evaluator_audit)
    )

    # Reconcile counts without conflating player-local, Engine-global and
    # Viewer-persistence sequence domains. This is reporting-only and reuses
    # already materialized metrics; it performs no new inference or Evaluator call.
    try:
        from viewer.audit_metric_reconciliation import (
            build_metric_reconciliation,
            format_metric_reconciliation,
        )
    except ImportError:
        from audit_metric_reconciliation import (
            build_metric_reconciliation,
            format_metric_reconciliation,
        )
    metric_reconciliation = build_metric_reconciliation(
        decision_context=report.get("decision_context_metrics"),
        integrated=report.get("integrated_audit_metrics"),
        session_events=report.get("session_event_metrics"),
        evaluator_decisions=report.get("action_evaluator_decision_metrics"),
        contextual_evaluator=report.get("contextual_ppo_evaluator_metrics"),
    )
    report["metric_reconciliation"] = metric_reconciliation
    markdown_documents["audit_reconciliacao_metricas.md"] = (
        format_metric_reconciliation(metric_reconciliation)
    )

    try:
        from viewer.session_result_reconciliation import (
            build_session_result_reconciliation, format_session_result_reconciliation,
        )
    except ImportError:
        from session_result_reconciliation import (
            build_session_result_reconciliation, format_session_result_reconciliation,
        )
    session_result_reconciliation = build_session_result_reconciliation(
        report.get("team_progression_metrics"), session_metadata=report.get("session_metadata")
    )
    report["session_result_reconciliation"] = session_result_reconciliation
    markdown_documents["audit_resultado_sessao.md"] = (
        format_session_result_reconciliation(session_result_reconciliation)
    )
    for finding in session_result_reconciliation.get("issues", []):
        add_issue(report, "HIGH", finding["code"], "Sessão", "?", None,
                  finding["message"], finding.get("evidence"))

    # Canonical end-to-end decision trace. Context records are replayed from
    # their verified partition manifest; the trace does not infer matches from
    # round proximity and keeps the Evaluator recommendation diagnostic-only.
    trace_checkpoint_stage = f"end_to_end_decision_trace_v4_{checkpoint_match_key}"
    trace_code_input = repository_root / "viewer" / "decision_trace_audit.py"
    trace_checkpoint_inputs = [
        *evaluator_checkpoint_inputs,
        *([trace_code_input] if trace_code_input.is_file() else []),
        *(path for path in composition_checkpoint_inputs if Path(path).is_file()),
    ]
    with resource_monitor.measure(
        "end_to_end_decision_trace", trace_checkpoint_inputs
    ) as trace_stage:
        decision_trace_audit = checkpoint_store.load_json(
            trace_checkpoint_stage,
            trace_checkpoint_inputs,
            disk_backed_arrays={"records": DiskBackedJsonEntries},
        )
        if decision_trace_audit is None:
            decision_trace_audit = build_end_to_end_decision_trace(
                evaluator_decision_audit,
                report.get("decision_timeline", []),
                composition_records,
                report.get("round_outcome_timeline", []),
                decision_context_records=evaluator_context_records,
                match_id=session_match_id,
            )
            checkpoint_store.save_json(
                trace_checkpoint_stage, trace_checkpoint_inputs, decision_trace_audit
            )
            trace_stage["checkpoint_hit"] = False
        else:
            trace_stage["checkpoint_hit"] = True
            resource_monitor.progress(
                trace_stage, decision_trace_audit.get("decision_count", 0)
            )
        trace_stage["records_processed"] = decision_trace_audit.get("decision_count", 0)
    report["end_to_end_decision_trace"] = decision_trace_audit
    report["end_to_end_decision_trace_metrics"] = {
        "schema_version": decision_trace_audit["schema_version"],
        "decision_count": decision_trace_audit["decision_count"],
        "status_counts": decision_trace_audit["status_counts"],
        "evidence_domain_counts": decision_trace_audit["evidence_domain_counts"],
        "by_player": decision_trace_audit["by_player"],
        "by_round": decision_trace_audit["by_round"],
        "by_action": decision_trace_audit["by_action"],
        "strategy_metrics": decision_trace_audit["strategy_metrics"],
        "composition_plan_metrics": decision_trace_audit["composition_plan_metrics"],
    }
    markdown_documents["audit_trilha_decisao_ppo.md"] = (
        format_end_to_end_decision_trace(decision_trace_audit)
    )

    # Excess-gold audit reuses the canonical PPO trace and Viewer SQLite evidence.
    # It is intentionally downstream of inference and never enters the Trainer.
    try:
        from viewer.excess_gold_audit import (
            build_excess_gold_audit,
            format_excess_gold_audit,
            load_excess_gold_trace_records_from_sqlite_sessions,
        )
    except ImportError:
        from excess_gold_audit import (
            build_excess_gold_audit,
            format_excess_gold_audit,
            load_excess_gold_trace_records_from_sqlite_sessions,
        )
    additional_session_databases = []
    current_session_database = (session_root / "viewer_session.sqlite3").resolve()
    for extra_session in args.excess_gold_session:
        database = (
            extra_session / "viewer_session.sqlite3"
            if extra_session.is_dir() else extra_session
        ).expanduser().resolve()
        if database == current_session_database:
            continue
        if not database.is_file():
            parser.error(f"SQLite da sessão adicional não encontrado: {database}")
        additional_session_databases.append(str(database))
    additional_session_databases = sorted(set(additional_session_databases))
    additional_trace_records = (
        load_excess_gold_trace_records_from_sqlite_sessions(additional_session_databases)
        if additional_session_databases else []
    )
    excess_gold_audit = build_excess_gold_audit([
        decision_trace_audit,
        {"records": additional_trace_records},
    ])
    report["excess_gold_audit_metrics"] = {
        "schema_version": excess_gold_audit["schema_version"],
        "decision_count": excess_gold_audit["decision_count"],
        "match_count": excess_gold_audit["match_count"],
        "player_match_count": excess_gold_audit["player_match_count"],
        "status_counts": excess_gold_audit["status_counts"],
    }
    markdown_documents["audit_ouro_excedente_ppo.md"] = (
        format_excess_gold_audit(excess_gold_audit)
    )

    try:
        from viewer.planner_controller_audit import (
            build_planner_controller_coverage_audit,
            format_planner_controller_coverage_audit,
        )
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
    except ImportError:
        from planner_controller_audit import (
            build_planner_controller_coverage_audit,
            format_planner_controller_coverage_audit,
        )
        from partitioned_artifacts import DiskBackedJsonEntries

    planner_controller_checkpoint_stage = (
        f"planner_controller_coverage_v1_{checkpoint_match_key}"
    )
    planner_controller_checkpoint_inputs = [
        *trace_checkpoint_inputs,
        *(path for path in composition_checkpoint_inputs if Path(path).is_file()),
    ]
    with resource_monitor.measure(
        "planner_controller_coverage", planner_controller_checkpoint_inputs
    ) as planner_controller_stage:
        planner_controller_audit = checkpoint_store.load_json(
            planner_controller_checkpoint_stage,
            planner_controller_checkpoint_inputs,
            disk_backed_arrays={"records": DiskBackedJsonEntries},
        )
        if planner_controller_audit is None:
            planner_controller_audit = build_planner_controller_coverage_audit(
                decision_trace_audit,
                composition_report,
                composition_artifact_found=(use_sqlite_composition or diagnostics_path.is_file()),
                parse_errors=composition_errors,
                progress_callback=lambda count: resource_monitor.progress(
                    planner_controller_stage, count
                ),
            )
            checkpoint_store.save_json(
                planner_controller_checkpoint_stage,
                planner_controller_checkpoint_inputs,
                planner_controller_audit,
            )
            planner_controller_stage["checkpoint_hit"] = False
        else:
            planner_controller_stage["checkpoint_hit"] = True
            resource_monitor.progress(
                planner_controller_stage,
                planner_controller_audit.get("decision_count", 0),
            )
        planner_controller_stage["records_processed"] = planner_controller_audit.get(
            "decision_count", 0
        )
    report["planner_controller_coverage_audit"] = planner_controller_audit
    report["planner_controller_coverage_metrics"] = {
        "schema_version": planner_controller_audit["schema_version"],
        "decision_count": planner_controller_audit["decision_count"],
        "composition_artifact": planner_controller_audit["composition_artifact"],
        "planner": planner_controller_audit["planner"],
        "economic_controller": planner_controller_audit["economic_controller"],
        "ppo_delivery_status_counts": planner_controller_audit["ppo_delivery_status_counts"],
        "by_player": planner_controller_audit["by_player"],
        "by_round": planner_controller_audit["by_round"],
    }
    markdown_documents["audit_planner_controller_cobertura.md"] = (
        format_planner_controller_coverage_audit(planner_controller_audit)
    )
    economic_checkpoint_stage = f"economic_controller_decisions_v2_{checkpoint_match_key}"
    economic_checkpoint_inputs = [
        *evaluator_checkpoint_inputs,
        *(path for path in composition_checkpoint_inputs if Path(path).is_file()),
    ]
    with resource_monitor.measure(
        "economic_controller_decisions", economic_checkpoint_inputs
    ) as economic_stage:
        economic_controller_audit = checkpoint_store.load_json(
            economic_checkpoint_stage,
            economic_checkpoint_inputs,
            disk_backed_arrays={("records",): DiskBackedJsonEntries},
        )
        if economic_controller_audit is None:
            economic_controller_audit = build_economic_controller_decision_audit(
                evaluator_decision_audit,
                composition_records,
                progress_callback=lambda count: resource_monitor.progress(
                    economic_stage, count
                ),
            )
            checkpoint_store.save_json(
                economic_checkpoint_stage,
                economic_checkpoint_inputs,
                economic_controller_audit,
            )
            economic_stage["checkpoint_hit"] = False
        else:
            economic_stage["checkpoint_hit"] = True
            resource_monitor.progress(
                economic_stage,
                int(composition_report.get("record_count", 0))
                + len(evaluator_decision_audit.get("records", [])),
            )
        economic_stage["records_processed"] = economic_stage["progress_records"]
    report["economic_controller_decision_audit"] = economic_controller_audit
    report["economic_controller_decision_metrics"] = {
        "schema_version": economic_controller_audit["schema_version"],
        "decision_context_count": economic_controller_audit["decision_context_count"],
        "records_with_identity": economic_controller_audit["records_with_identity"],
        "correlated_action_count": economic_controller_audit["correlated_action_count"],
        "composition_identity_matched_count": economic_controller_audit["composition_identity_matched_count"],
        "controller_execution_count": economic_controller_audit["controller_execution_count"],
        "correlated_controller_execution_count": economic_controller_audit["correlated_controller_execution_count"],
        "posture_available_count": economic_controller_audit["posture_available_count"],
        "status_counts": economic_controller_audit["status_counts"],
        "correlated_status_counts": economic_controller_audit["correlated_status_counts"],
        "execution_rate_over_correlated_actions": economic_controller_audit["execution_rate_over_correlated_actions"],
        "availability_rate_over_correlated_actions": economic_controller_audit["availability_rate_over_correlated_actions"],
    }
    markdown_documents["audit_economia.md"] = (
        format_economic_controller_decision_audit(economic_controller_audit)
    )
    integrated_index["producer_counts"]["economic_controller"] = (
        economic_controller_audit["controller_execution_count"]
    )
    integrated_index["source_presence"]["economic_controller"] = (
        economic_controller_audit["controller_execution_count"] > 0
    )
    integrated_index["missing_producers"] = [
        name for name, present in integrated_index["source_presence"].items() if not present
    ]
    integrated_index["economic_controller_decision_metrics"] = (
        report["economic_controller_decision_metrics"]
    )
    report["integrated_audit_index"] = integrated_index
    report["integrated_audit_metrics"]["economic_controller_decision_metrics"] = (
        report["economic_controller_decision_metrics"]
    )

    strategic_checkpoint_stage = f"strategic_planner_decisions_v2_{checkpoint_match_key}"
    strategic_checkpoint_inputs = [
        *evaluator_checkpoint_inputs,
        *(path for path in composition_checkpoint_inputs if Path(path).is_file()),
    ]
    with resource_monitor.measure(
        "strategic_planner_decisions", strategic_checkpoint_inputs
    ) as strategic_stage:
        strategic_planner_audit = checkpoint_store.load_json(
            strategic_checkpoint_stage,
            strategic_checkpoint_inputs,
            disk_backed_arrays={("records",): DiskBackedJsonEntries},
        )
        if strategic_planner_audit is None:
            strategic_planner_audit = build_strategic_planner_decision_audit(
                composition_records,
                evaluator_decision_audit,
                progress_callback=lambda count: resource_monitor.progress(
                    strategic_stage, count
                ),
            )
            checkpoint_store.save_json(
                strategic_checkpoint_stage,
                strategic_checkpoint_inputs,
                strategic_planner_audit,
            )
            strategic_stage["checkpoint_hit"] = False
        else:
            strategic_stage["checkpoint_hit"] = True
            resource_monitor.progress(
                strategic_stage,
                len(evaluator_decision_audit.get("records", []))
                + int(composition_report.get("record_count", 0)),
            )
        strategic_stage["records_processed"] = strategic_stage["progress_records"]
    report["strategic_planner_decision_audit"] = strategic_planner_audit
    report["strategic_planner_decision_metrics"] = {
        "schema_version": strategic_planner_audit["schema_version"],
        "record_count": strategic_planner_audit["record_count"],
        "correlated_record_count": strategic_planner_audit["correlated_record_count"],
        "status_counts": strategic_planner_audit["status_counts"],
        "correlated_status_counts": strategic_planner_audit["correlated_status_counts"],
        "identity_unavailable_count": strategic_planner_audit["identity_unavailable_count"],
        "ambiguous_action_identity_count": strategic_planner_audit["ambiguous_action_identity_count"],
    }
    markdown_documents["audit_strategic_planner.md"] = (
        format_strategic_planner_decision_audit(strategic_planner_audit)
    )
    integrated_index["producer_counts"]["strategic_planner"] = strategic_planner_audit["record_count"]
    integrated_index["source_presence"]["strategic_planner"] = strategic_planner_audit["record_count"] > 0
    integrated_index["missing_producers"] = [
        name for name, present in integrated_index["source_presence"].items() if not present
    ]
    integrated_index["strategic_planner_decision_metrics"] = report["strategic_planner_decision_metrics"]
    report["integrated_audit_index"] = integrated_index
    report["integrated_audit_metrics"]["strategic_planner_decision_metrics"] = (
        report["strategic_planner_decision_metrics"]
    )

    evaluator_baseline_count = sum(
        bool(record.get("baseline")) for record in evaluator_decision_audit.get("records", [])
    )
    contextual_evaluator_count = sum(
        bool(record.get("contextual")) for record in evaluator_decision_audit.get("records", [])
    )
    integrated_index["producer_counts"]["action_evaluator_baseline"] = evaluator_baseline_count
    integrated_index["producer_counts"]["contextual_action_evaluator"] = contextual_evaluator_count
    integrated_index["source_presence"]["action_evaluator_baseline"] = evaluator_baseline_count > 0
    integrated_index["source_presence"]["contextual_action_evaluator"] = contextual_evaluator_count > 0
    integrated_index["missing_producers"] = [
        name for name, present in integrated_index["source_presence"].items() if not present
    ]
    integrated_index["action_evaluator_decision_metrics"] = report["action_evaluator_decision_metrics"]
    exact_reconciliation = reconcile_integrated_evaluator_comparisons(
        integrated_index, evaluator_decision_audit
    )
    report["integrated_audit_index"] = integrated_index
    report["integrated_audit_metrics"]["action_evaluator_decision_metrics"] = (
        report["action_evaluator_decision_metrics"]
    )
    report["integrated_audit_metrics"]["exact_evaluator_reconciliation"] = exact_reconciliation
    report["integrated_audit_metrics"]["recommendation_vs_ppo"] = (
        integrated_index["recommendation_vs_ppo"]
    )
    markdown_documents["audit_sessao_integrado.md"] = format_integrated_audit_markdown(
        integrated_index
    )

    root_manifest_path = session_root / "viewer_artifacts.manifest.json"
    if root_manifest_path.is_file():
        from viewer.partitioned_artifacts import validate_session_artifact_manifest
        try:
            root_manifest = validate_session_artifact_manifest(root_manifest_path)
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
            root_manifest = None
            report["artifact_manifest_metrics"] = {
                "local_integrity_verified": False,
                "integrity_scope": "local_filesystem_only",
                "validation_error": f"{type(exc).__name__}: {exc}",
            }
            report.setdefault("notes", []).append(
                "Manifesto raiz presente, mas sua validação falhou: "
                + f"{type(exc).__name__}: {exc}"
            )
        if root_manifest is not None:
            report["artifact_manifest_metrics"] = {
                "artifact_count": root_manifest["artifact_count"],
                "part_count": root_manifest["part_count"],
                "record_count": root_manifest["record_count"],
                "payload_size_bytes": root_manifest["payload_size_bytes"],
                "orphaned_part_count": root_manifest["orphaned_part_count"],
                "local_integrity_verified": True,
                "sha256_validation": "skipped_for_audit_performance",
                "integrity_scope": "local_filesystem_only",
            }
            markdown_documents["audit_integridade_artefatos.md"] = "\n".join([
                "# Integridade e reprodutibilidade dos artefatos da sessão",
                "",
                f"- Artefatos indexados: {root_manifest['artifact_count']}.",
                f"- Partes físicas indexadas: {root_manifest['part_count']}.",
                f"- Registros indexados: {root_manifest['record_count']}.",
                f"- Payload total: {root_manifest['payload_size_bytes']} bytes.",
                f"- Partes órfãs detectadas: {root_manifest['orphaned_part_count']}.",
                "- Integridade estrutural local: arquivos, tamanhos, contagens e partes órfãs verificados.",
                "- SHA-256 não recalculado durante a auditoria para evitar releitura integral dos payloads.",
                "- Envio ao GitHub: **desativado; os artefatos permanecem locais**.",
                "- Não considerar esta validação local como prova de reprodutibilidade no commit.",
                "",
            ])
    else:
        report.setdefault("notes", []).append(
            "Sessão sem viewer_artifacts.manifest.json; leitura em modo compatível com logs antigos."
        )

    # Inventory every session artifact and profile observed JSON fields.
    # Candidate destinations are not presented as proof of semantic use.
    try:
        from viewer.coverage_audit import (
            build_artifact_coverage_audit,
            format_artifact_coverage_markdown,
            build_sqlite_session_coverage_audit,
            format_sqlite_session_coverage_markdown,
        )
    except ImportError:
        from coverage_audit import (
            build_artifact_coverage_audit,
            format_artifact_coverage_markdown,
            build_sqlite_session_coverage_audit,
            format_sqlite_session_coverage_markdown,
        )
    repository_root = Path(__file__).resolve().parents[1]
    coverage_code_inputs = [
        repository_root / "viewer" / name
        for name in (
            "coverage_audit.py", "integrated_audit.py", "behavior_report.py",
            "composition_diagnostics.py", "planner_controller_audit.py",
            "strategic_direction_pivot_audit.py",
            "partitioned_artifacts.py", "audit_report_io.py",
        )
    ]
    scripts_root = repository_root / "scripts"
    coverage_code_inputs.extend(sorted(scripts_root.glob("audit*.py")))
    strategic_comparison_source = scripts_root / "strategic_economic_comparison.py"
    if strategic_comparison_source.is_file():
        coverage_code_inputs.append(strategic_comparison_source)
    generated_coverage_outputs = {
        "audit_report.json", "audit_execution_status.json", "artifact_coverage.json",
    }
    coverage_session_inputs = [
        path for path in session_root.iterdir()
        if path.is_file()
        and path.name not in generated_coverage_outputs
        and not path.name.endswith((".tmp", ".pyc"))
    ]
    coverage_checkpoint_inputs = [
        *coverage_session_inputs,
        *(path for path in coverage_code_inputs if path.is_file()),
    ]
    with resource_monitor.measure(
        "artifact_coverage", coverage_checkpoint_inputs
    ) as coverage_stage:
        coverage_audit = checkpoint_store.load_json(
            "artifact_coverage_v1", coverage_checkpoint_inputs
        )
        if coverage_audit is None:
            if (session_root / "viewer_session.sqlite3").is_file():
                sqlite_path = session_root / "viewer_session.sqlite3"
                sqlite_stat = sqlite_path.stat()
                sqlite_signature = (
                    int(sqlite_stat.st_size), int(sqlite_stat.st_mtime_ns),
                    int(sqlite_stat.st_ctime_ns),
                )
                sqlite_cache_key = str(sqlite_path.resolve())
                sqlite_integrity_preverified = (
                    _SQLITE_INTEGRITY_VERIFICATION_CACHE.get(sqlite_cache_key)
                    == sqlite_signature
                )
                coverage_audit = build_sqlite_session_coverage_audit(
                    session_root,
                    player_log_paths=tft_files,
                    verify_integrity=not sqlite_integrity_preverified,
                    progress_callback=lambda count: resource_monitor.progress(
                        coverage_stage, count
                    ),
                )
                # Reuse the verified identity only while the exact file signature
                # remains unchanged; otherwise the coverage reader performs its
                # own integrity check before profiling the database.
                _SQLITE_INTEGRITY_VERIFICATION_CACHE[sqlite_cache_key] = sqlite_signature
            else:
                coverage_audit = build_artifact_coverage_audit(
                    session_root,
                    progress_callback=lambda count: resource_monitor.progress(
                        coverage_stage, count
                    ),
                )
            checkpoint_store.save_json(
                "artifact_coverage_v1", coverage_checkpoint_inputs, coverage_audit
            )
            coverage_stage["checkpoint_hit"] = False
        else:
            coverage_stage["checkpoint_hit"] = True
            summary = coverage_audit.get("summary", {})
            resource_monitor.progress(
                coverage_stage,
                int(summary.get("logical_json_artifact_count", 0))
                + int(summary.get("physical_file_count", 0)),
            )
        coverage_stage["records_processed"] = coverage_stage["progress_records"]
    coverage_json_path = out_dir / "artifact_coverage.json"
    _write_json_report(coverage_json_path, coverage_audit)
    report["artifact_coverage_metrics"] = {
        "schema_version": coverage_audit["schema_version"],
        "status": coverage_audit["status"],
        "complete": coverage_audit["complete"],
        "summary": coverage_audit["summary"],
        "coverage_json": None,
        "coverage_json_storage": "internal_only",
    }
    markdown_documents["audit_cobertura_artefatos.md"] = (
        format_sqlite_session_coverage_markdown(coverage_audit)
        if coverage_audit.get("source") == "viewer_session.sqlite3"
        else format_artifact_coverage_markdown(coverage_audit)
    )
    if not coverage_audit["complete"]:
        report["issues"].append({
            "severity": "HIGH",
            "code": "ARTIFACT_COVERAGE_INCOMPLETE",
            "player": "Sessão",
            "round": "?",
            "step": None,
            "message": (
                "A cobertura dos artefatos/campos não foi comprovada. "
                "Consulte audit_cobertura_artefatos.md; o JSON detalhado fica no cache local interno."
            ),
            "evidence": coverage_audit["summary"],
        })
        report["summary"]["HIGH"] = report["summary"].get("HIGH", 0) + 1

    # Build the explainable, player-by-player synthesis only after all
    # decision-domain audits and coverage checks have completed.
    try:
        from viewer.behavior_report import (
            build_behavioral_report,
            format_behavioral_report_markdown,
            format_audit_html,
        )
    except ImportError:
        from behavior_report import (
            build_behavioral_report,
            format_behavioral_report_markdown,
            format_audit_html,
        )
    behavioral_report = build_behavioral_report(report)
    report["behavioral_report"] = behavioral_report
    report["behavioral_report_metrics"] = {
        "schema_version": behavioral_report["schema_version"],
        "report_version": behavioral_report["report_version"],
        "player_count": behavioral_report["summary"]["players"],
        "decision_count": behavioral_report["summary"]["decisions"],
        "finding_count": behavioral_report["summary"]["findings"],
        "limitation_count": len(behavioral_report["limitations"]),
    }
    _write_json_report(out_dir / "behavioral_report.json", behavioral_report)
    markdown_documents["audit_relatorio_comportamental.md"] = (
        format_behavioral_report_markdown(behavioral_report)
    )

    # Publish the consolidated quality audit and its lossless chapters.
    # The obsolete legacy evaluator chapter is omitted; the current-schema
    # per-decision evaluator chapter and its exact correlations are published.
    markdown_stage = resource_monitor.start("markdown_consolidation")
    quality_documents = build_consolidated_quality_audit(markdown_documents)
    # Canonical domain reports remain independently navigable; the consolidated
    # chapters are an additional handoff, not a replacement for these sources.
    preserve_canonical_quality_reports(quality_documents, markdown_documents)
    # Keep the coverage chapter both in the navigable consolidated report and
    # as a standalone artifact that the Viewer can persist beside the reports.
    quality_documents["audit_cobertura_artefatos.md"] = (
        format_sqlite_session_coverage_markdown(coverage_audit)
        if coverage_audit.get("source") == "viewer_session.sqlite3"
        else format_artifact_coverage_markdown(coverage_audit)
    )
    markdown_documents.clear()
    markdown_documents.update(quality_documents)

    # Compact handoff: context, opportunity costs, evaluator comparison,
    # unit identity and any explicitly captured per-unit combat damage.
    from viewer.audit_context_export import build_context_markdown_documents
    markdown_documents.update(build_context_markdown_documents(report))

    resource_monitor.finish(markdown_stage, records_processed=len(markdown_documents))

    markdown_persistence_stage = resource_monitor.start("markdown_persistence")
    written_reports = finalize_markdown_documents(markdown_dir, markdown_documents)
    resource_monitor.finish(
        markdown_persistence_stage,
        records_processed=len(written_reports),
    )
    report["resource_metrics"] = resource_monitor.to_dict()
    performance_report = format_audit_resource_metrics_markdown(report["resource_metrics"])
    performance_reports = finalize_markdown_documents(
        markdown_dir, {"audit_performance.md": performance_report}, prune_stale=False
    )
    written_reports.extend(
        filename for filename in performance_reports if filename not in written_reports
    )

    exit_code = int(
        args.strict and any(
            issue["severity"] in ("CRITICAL", "HIGH") for issue in report["issues"]
        )
    )
    report["execution_status"] = {
        "schema_version": 1,
        "status": "completed",
        "complete": True,
        "exit_code": exit_code,
    }

    # Print only the Markdown deliverables. The subprocess boundary uses a
    # compact execution envelope; domain findings remain Markdown documents.
    try:
        print(general_md)
        print("\nRelatórios Markdown salvos em:")
        for filename in written_reports:
            print(f"- {markdown_dir / filename}")
    except (BrokenPipeError, OSError):
        pass

    publication_stage = resource_monitor.start("execution_status_publication")
    status_path = out_dir / "audit_execution_status.json"
    _write_json_report(status_path, {
        "schema_version": 1,
        "status": "completed",
        "complete": True,
        "exit_code": exit_code,
        "summary": dict(report.get("summary", {})),
        "entries_read": int(report.get("entries_read", 0) or 0),
        "players_seen": list(report.get("players_seen", [])),
        "markdown_reports": written_reports,
        "resource_metrics": report.get("resource_metrics", {}),
    })
    resource_monitor.finish(publication_stage, records_processed=1)

    # Release every disk-backed report store only after all Markdown and
    # execution-status outputs have been persisted. The registry also covers
    # nested audit records and temporary stores created on exceptional paths.
    cleanup_stage = resource_monitor.start("temporary_store_cleanup")
    close_all_temporary_audit_stores()
    integrated_groups = (
        report.get("integrated_audit_index", {}).get("groups")
        if isinstance(report.get("integrated_audit_index"), dict) else None
    )
    if callable(getattr(integrated_groups, "close", None)):
        integrated_groups.close()
    resource_monitor.finish(cleanup_stage, records_processed=1)
    return exit_code



def main() -> int:
    """Run the audit with an external fail-closed execution status."""
    try:
        faulthandler.enable(all_threads=True)
    except (OSError, RuntimeError):
        pass
    status_path = None
    telemetry_path = None
    try:
        status_parser = argparse.ArgumentParser(add_help=False)
        status_parser.add_argument("input", type=Path)
        status_parser.add_argument("--out-dir", type=Path)
        status_args, _ = status_parser.parse_known_args()
        source = status_args.input
        default_root = source if source.is_dir() else source.parent
        output_root = status_args.out_dir or (default_root / ".audit_internal")
        output_root.mkdir(parents=True, exist_ok=True)
        (output_root / "audit_report.json").unlink(missing_ok=True)
        status_path = output_root / "audit_execution_status.json"
        telemetry_path = output_root / "audit_resource_metrics.json"
        telemetry_path.unlink(missing_ok=True)
        running_status = {
            "schema_version": 1,
            "status": "running",
            "complete": False,
        }
        _write_json_report(status_path, running_status)
    except SystemExit:
        raise
    except Exception:
        # The actual parser remains authoritative; status setup must not mask it.
        status_path = None

    try:
        exit_code = _run_main()
    except BaseException as exc:
        original_traceback = traceback.format_exc()
        cleanup_error = None
        try:
            from viewer.partitioned_artifacts import close_all_temporary_audit_stores
        except ImportError:
            from partitioned_artifacts import close_all_temporary_audit_stores
        try:
            close_all_temporary_audit_stores()
        except BaseException as cleanup_exc:
            cleanup_error = {
                "type": type(cleanup_exc).__name__,
                "message": str(cleanup_exc),
                "traceback": traceback.format_exc(),
            }
            print(
                "Falha adicional ao fechar armazenamentos SQLite temporários:\n"
                + cleanup_error["traceback"],
                file=sys.stderr,
            )
        failure = {
            "schema_version": 1,
            "status": "incomplete",
            "complete": False,
            "error": f"{type(exc).__name__}: {exc}",
            "traceback": original_traceback,
        }
        if cleanup_error is not None:
            failure["cleanup_error"] = cleanup_error
        if status_path is not None:
            try:
                _write_json_report(status_path, failure)
            except OSError:
                pass

        raise

    completion = {
        "schema_version": 1,
        "status": "completed",
        "complete": True,
        "exit_code": exit_code,
    }
    if status_path is not None:
        previous = {}
        try:
            previous = json.loads(status_path.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            pass
        if isinstance(previous, dict):
            completion = {**previous, **completion}
        _write_json_report(status_path, completion)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
