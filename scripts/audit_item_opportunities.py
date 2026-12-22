#!/usr/bin/env python3
"""Audit real item craft/equip opportunities from decision-boundary snapshots.

Only catalog-backed recipes and native target-fit matrices count as opportunities.
Missing recipe/target evidence is reported as inconclusive, never as a missed craft.
"""
from __future__ import annotations
import argparse
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any


def _mapping(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def _flatten_slots(value: Any) -> list[Any]:
    result = []
    for item in _list(value):
        result.extend(item if isinstance(item, list) else [item])
    return result


def _item_id(value: Any) -> str | None:
    if isinstance(value, str) and value:
        return value
    if isinstance(value, dict):
        candidate = value.get("id", value.get("api_name", value.get("apiName", value.get("name"))))
        return candidate if isinstance(candidate, str) and candidate else None
    return None


def _unit_items(unit: Any) -> list[str]:
    unit = _mapping(unit)
    for key in ("items", "equipped_items", "item_ids"):
        values = unit.get(key)
        if isinstance(values, list):
            return [item for value in values if (item := _item_id(value))]
    return []


def _occupied_targets(state: dict[str, Any]) -> list[tuple[int, str, dict[str, Any]]]:
    targets = []
    for location, offset in (("board", 0), ("bench", 28)):
        for slot, raw in enumerate(_flatten_slots(state.get(location))):
            unit = _mapping(raw)
            uuid = unit.get("uuid", unit.get("unit_uuid"))
            if unit and unit.get("occupied", True) and isinstance(uuid, str) and uuid and len(_unit_items(unit)) < 3:
                targets.append((offset + slot, uuid, unit))
    return targets


def _state_for(row: dict[str, Any], key: str) -> dict[str, Any]:
    payload = _mapping(row.get("payload"))
    direct = _mapping(row.get(key))
    if direct:
        return direct
    nested = _mapping(payload.get(key))
    if nested:
        return nested
    item_audit = _mapping(payload.get("item_audit"))
    return _mapping(item_audit.get("before" if key == "state_before" else "after"))


def _matrix(state: dict[str, Any], name: str, nested_name: str) -> list[Any] | None:
    value = state.get(name)
    if value is None:
        value = _mapping(_mapping(state.get("semantic_state")).get("items")).get(nested_name)
    if value is None:
        value = _mapping(_mapping(state.get("semantic")).get("items")).get(nested_name)
    return value if isinstance(value, list) else None


def _finite_fit(matrix: list[Any] | None, row: int,
                targets: list[tuple[int, str, dict[str, Any]]]) -> tuple[float | None, str | None]:
    if matrix is None or row >= len(matrix) or not isinstance(matrix[row], list):
        return None, None
    values = []
    for slot, uuid, _ in targets:
        row_values = matrix[row]
        if slot >= len(row_values):
            continue
        value = row_values[slot]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
            continue
        values.append((max(0.0, min(1.0, float(value))), uuid))
    return max(values, key=lambda item: item[0]) if values else (None, None)



def _target_context(targets: list[tuple[int, str, dict[str, Any]]], uuid: str | None) -> dict[str, Any] | None:
    for slot, candidate_uuid, unit in targets:
        if candidate_uuid == uuid:
            return {
                "uuid": candidate_uuid,
                "slot": slot,
                "location": "board" if slot < 28 else "bench",
                "champion_id": unit.get("champion_id", unit.get("api_name")),
                "star": unit.get("star"),
                "role": unit.get("role", unit.get("role_name")),
                "traits": unit.get("trait_names", unit.get("traits", [])),
            }
    return None


def _component_counts(values: Any) -> Counter[str]:
    return Counter(value for raw in _list(values) if (value := _item_id(raw)))


def _reservation_reasons(state: dict[str, Any]) -> dict[str, str]:
    raw = state.get("item_component_reservations", state.get("reserved_components"))
    result: dict[str, str] = {}
    if isinstance(raw, dict):
        for component, reason in raw.items():
            if isinstance(component, str) and isinstance(reason, str) and reason.strip():
                result[component] = reason.strip()
    elif isinstance(raw, list):
        for entry in raw:
            if not isinstance(entry, dict):
                continue
            component, reason = entry.get("component_id", entry.get("id")), entry.get("reason")
            if isinstance(component, str) and isinstance(reason, str) and reason.strip():
                result[component] = reason.strip()
    return result


def _craft_conversion_verified(before: dict[str, Any], after: dict[str, Any],
                               first: str, second: str, target_uuid: str | None) -> bool:
    before_components = _component_counts(before.get("item_components", before.get("item_components_after")))
    after_components = _component_counts(after.get("item_components", after.get("item_components_after")))
    if before_components[first] - after_components[first] < 1:
        return False
    if before_components[second] - after_components[second] < (2 if first == second else 1):
        return False
    if not target_uuid:
        return False
    old_items, new_items = set(), set()
    for unit in _flatten_slots(before.get("board")) + _flatten_slots(before.get("bench")):
        unit = _mapping(unit)
        if unit.get("uuid", unit.get("unit_uuid")) == target_uuid:
            old_items.update(_unit_items(unit))
    for unit in _flatten_slots(after.get("board")) + _flatten_slots(after.get("bench")):
        unit = _mapping(unit)
        if unit.get("uuid", unit.get("unit_uuid")) == target_uuid:
            new_items.update(_unit_items(unit))
    return bool(new_items - old_items)



def _equip_conversion_verified(before: dict[str, Any], after: dict[str, Any],
                              item_id: str, target_uuid: str | None) -> bool:
    before_inventory = _component_counts(before.get("item_inventory", before.get("item_inventory_after")))
    after_inventory = _component_counts(after.get("item_inventory", after.get("item_inventory_after")))
    if before_inventory[item_id] - after_inventory[item_id] < 1 or not target_uuid:
        return False
    old_items, new_items = set(), set()
    for unit in _flatten_slots(before.get("board")) + _flatten_slots(before.get("bench")):
        unit = _mapping(unit)
        if unit.get("uuid", unit.get("unit_uuid")) == target_uuid:
            old_items.update(_unit_items(unit))
    for unit in _flatten_slots(after.get("board")) + _flatten_slots(after.get("bench")):
        unit = _mapping(unit)
        if unit.get("uuid", unit.get("unit_uuid")) == target_uuid:
            new_items.update(_unit_items(unit))
    return item_id in (new_items - old_items)


def audit_item_opportunities(records: list[dict[str, Any]], catalog: dict[str, Any],
                              fit_threshold: float = 0.05) -> dict[str, Any]:
    """Classify opportunities proven by the active catalog and native fit evidence."""
    if not isinstance(catalog, dict) or not isinstance(catalog.get("components"), list) or not isinstance(catalog.get("items"), list):
        raise ValueError("Active item catalog must contain components and items arrays.")
    component_ids = [value for raw in catalog["components"] if (value := _item_id(raw))]
    recipes = []
    for item in catalog["items"]:
        if not isinstance(item, dict) or item.get("unit_equipable", True) is not True:
            continue
        pair = item.get("recipe_components")
        if not isinstance(pair, list) or len(pair) != 2:
            continue
        first, second = _item_id(pair[0]), _item_id(pair[1])
        if first in component_ids and second in component_ids:
            recipes.append({"item_id": _item_id(item), "first": first, "second": second})
    metrics: Counter[str] = Counter()
    observations = []
    for row_index, row in enumerate(records):
        if not isinstance(row, dict):
            continue
        before, after = _state_for(row, "state_before"), _state_for(row, "state_after")
        payload = _mapping(row.get("payload"))
        components = before.get("item_components", before.get("item_components_after"))
        component_evidence = isinstance(components, list)
        counts = _component_counts(components)
        order = [_item_id(value) for value in before.get("item_component_catalog", component_ids)]
        order_index = {value: index for index, value in enumerate(order) if value}
        target_snapshot_available = isinstance(before.get("board"), list) and isinstance(before.get("bench"), list)
        targets = _occupied_targets(before)
        recipe_fit = _matrix(before, "item_recipe_target_fit", "recipe_target_fit")
        reservations = _reservation_reasons(before)
        selected_action = row.get("selected_action", payload.get("selected_action"))
        action_kind = selected_action[0] if isinstance(selected_action, list) and selected_action else None
        decision = _mapping(_mapping(payload.get("item_audit")).get("decision"))
        action_name = str(payload.get("action_name", row.get("action_name", ""))).upper()
        craft_selected = action_kind == 8 or decision.get("operation") == "craft_and_equip" or action_name == "CRAFT_AND_EQUIP"
        selected_first = decision.get("first_component", decision.get("first_component_id"))
        selected_second = decision.get("second_component", decision.get("second_component_id"))
        selected_target = decision.get("target_uuid", decision.get("target"))
        if isinstance(selected_target, dict):
            selected_target = selected_target.get("uuid")
        target_by_slot = {slot: uuid for slot, uuid, _ in targets}
        if selected_target not in target_by_slot.values():
            selected_target = None
        if not selected_target and isinstance(selected_action, list):
            target_index = selected_action[3] if craft_selected and len(selected_action) > 3 else (
                selected_action[2] if action_kind == 7 and len(selected_action) > 2 else None)
            if isinstance(target_index, int):
                selected_target = target_by_slot.get(target_index)
        if craft_selected and (not selected_first or not selected_second) and isinstance(selected_action, list):
            first_index = selected_action[1] if len(selected_action) > 1 else -1
            second_index = selected_action[2] if len(selected_action) > 2 else -1
            if isinstance(first_index, int) and 0 <= first_index < len(order):
                selected_first = order[first_index]
            if isinstance(second_index, int) and 0 <= second_index < len(order):
                selected_second = order[second_index]
        if craft_selected:
            metrics["craft_actions"] += 1
            verified = _craft_conversion_verified(before, after, str(selected_first or ""),
                                                  str(selected_second or ""), selected_target)
            metrics["successful_crafts" if verified else "craft_actions_without_verified_conversion"] += 1

        inventory = before.get("item_inventory", before.get("item_inventory_after"))
        inventory_fit = _matrix(before, "item_inventory_target_fit", "inventory_target_fit")
        equip_selected = action_kind == 7 or decision.get("operation") in ("equip_from_inventory", "equip_inventory_item")
        if equip_selected:
            metrics["equip_actions"] += 1
        equip_observations = []
        if isinstance(inventory, list):
            for inventory_slot, raw_item in enumerate(inventory[:9]):
                item_id = _item_id(raw_item)
                if not item_id:
                    continue
                if not target_snapshot_available:
                    metrics["inconclusive_inventory_fit_observations"] += 1
                    equip_observations.append({"item_id": item_id, "status": "inconclusive", "reason": "native_target_snapshot_missing"})
                    continue
                if not targets:
                    metrics["no_legal_equip_target_observations"] += 1
                    equip_observations.append({"item_id": item_id, "status": "no_legal_target"})
                    continue
                best_fit, best_uuid = _finite_fit(inventory_fit, inventory_slot, targets)
                if best_fit is None:
                    metrics["inconclusive_inventory_fit_observations"] += 1
                    equip_observations.append({"item_id": item_id, "status": "inconclusive"})
                    continue
                if best_fit > fit_threshold:
                    metrics["useful_inventory_equip_opportunities"] += 1
                    selected_slot = selected_action[1] if isinstance(selected_action, list) and len(selected_action) > 1 else -1
                    if not (equip_selected and selected_slot == inventory_slot
                            and (not selected_target or selected_target == best_uuid)):
                        metrics["useful_inventory_equip_not_selected"] += 1
                    equip_observations.append({
                        "item_id": item_id, "status": "useful_available",
                        "best_target_uuid": best_uuid, "best_target_fit": best_fit,
                        "best_target_context": _target_context(targets, best_uuid),
                    })
                else:
                    metrics["neutral_inventory_equip_opportunities"] += 1
                    equip_observations.append({
                        "item_id": item_id, "status": "neutral_available",
                        "best_target_uuid": best_uuid, "best_target_fit": best_fit,
                        "best_target_context": _target_context(targets, best_uuid),
                    })
        if equip_selected:
            item_id = decision.get("item_id")
            if not isinstance(item_id, str) and isinstance(selected_action, list):
                slot = selected_action[1] if len(selected_action) > 1 else -1
                item_id = _item_id(inventory[slot]) if isinstance(inventory, list) and isinstance(slot, int) and 0 <= slot < len(inventory) else None
            verified = _equip_conversion_verified(before, after, item_id or "", selected_target)
            metrics["successful_equips" if verified else "equip_actions_without_verified_conversion"] += 1

        row_observations = []
        if component_evidence:
            for recipe in recipes:
                first, second = recipe["first"], recipe["second"]
                if counts[first] < (2 if first == second else 1) or (first != second and counts[second] < 1):
                    continue
                metrics["recipe_available_observations"] += 1
                if first in reservations or second in reservations:
                    reasons = {key: reservations[key] for key in (first, second) if key in reservations}
                    metrics["reserved_recipe_observations"] += 1
                    row_observations.append({**recipe, "status": "reserved_justified", "reservation_reasons": reasons})
                    continue
                if not target_snapshot_available:
                    metrics["inconclusive_recipe_observations"] += 1
                    row_observations.append({**recipe, "status": "inconclusive", "reason": "native_target_snapshot_missing"})
                    continue
                if not targets:
                    metrics["no_legal_target_observations"] += 1
                    row_observations.append({**recipe, "status": "no_legal_target"})
                    continue
                if recipe_fit is None or first not in order_index or second not in order_index:
                    metrics["inconclusive_recipe_observations"] += 1
                    row_observations.append({**recipe, "status": "inconclusive", "reason": "native_recipe_target_fit_missing"})
                    continue
                matrix_row = min(order_index[first], order_index[second]) * 10 + max(order_index[first], order_index[second])
                best_fit, best_uuid = _finite_fit(recipe_fit, matrix_row, targets)
                if best_fit is None:
                    metrics["inconclusive_recipe_observations"] += 1
                    status = "inconclusive"
                elif best_fit > fit_threshold:
                    metrics["useful_recipe_opportunities"] += 1
                    status = "useful_available"
                    selected_pair = {str(selected_first), str(selected_second)}
                    if not (craft_selected and selected_pair == {first, second}
                            and (not selected_target or selected_target == best_uuid)):
                        metrics["useful_recipe_not_selected"] += 1
                else:
                    metrics["neutral_recipe_opportunities"] += 1
                    status = "neutral_available"
                row_observations.append({**recipe, "status": status,
                                         "best_target_uuid": best_uuid, "best_target_fit": best_fit,
                                         "best_target_context": _target_context(targets, best_uuid)})
        if row_observations or equip_observations:
            observations.append({
                "row_index": row_index, "player_id": row.get("player_id", payload.get("player_id")),
                "round": row.get("round", payload.get("round")),
                "stage": before.get("stage", row.get("stage", payload.get("stage"))),
                "composition_direction": _mapping(before.get("strategy")).get("composition_direction"),
                "action_kind": action_kind,
                "recipes": row_observations, "inventory_equip": equip_observations,
            })
    return {
        "schema_version": 1, "catalog_set_id": catalog.get("set_id"),
        "decision_rows": len(records), "metrics": dict(metrics), "observations": observations,
        "interpretation": {
            "useful_recipe_not_selected": "Review signal only; not a confirmed mistake without persistence and downstream context.",
            "inconclusive": "Missing native target-fit or inventory evidence is not counted as a missed opportunity.",
            "neutral_available": "A legal recipe with no material native target fit is neutral, not a craft obligation.",
            "reserved_justified": "A component is reserved only when the snapshot carries an explicit non-empty reason.",
        },
    }


def render_markdown(report: dict[str, Any]) -> str:
    metrics = report["metrics"]
    lines = [
        "# Item craft/equip opportunity audit", "",
        f"- Catalog: {report.get('catalog_set_id') or 'unknown'}",
        f"- Decision rows: {report['decision_rows']}",
        f"- Available recipes: {metrics.get('recipe_available_observations', 0)}",
        f"- Useful opportunities: {metrics.get('useful_recipe_opportunities', 0)}",
        f"- Neutral recipes: {metrics.get('neutral_recipe_opportunities', 0)}",
        f"- Explicitly justified reservations: {metrics.get('reserved_recipe_observations', 0)}",
        f"- No legal target: {metrics.get('no_legal_target_observations', 0)}",
        f"- Inconclusive: {metrics.get('inconclusive_recipe_observations', 0)}",
        f"- Useful but not selected (review only): {metrics.get('useful_recipe_not_selected', 0)}",
        f"- Craft actions: {metrics.get('craft_actions', 0)}",
        f"- Verified crafts: {metrics.get('successful_crafts', 0)}",
        f"- Crafts without verified conversion: {metrics.get('craft_actions_without_verified_conversion', 0)}",
        f"- Useful inventory equip opportunities: {metrics.get('useful_inventory_equip_opportunities', 0)}",
        f"- Useful equips not selected (review only): {metrics.get('useful_inventory_equip_not_selected', 0)}",
        f"- Equip actions / verified: {metrics.get('equip_actions', 0)} / {metrics.get('successful_equips', 0)}",
        "", "## Interpretation", "",
        "- An available recipe is not automatically a useful item.",
        "- A useful recipe is not automatically mandatory: alternatives are recorded, not policy labels.",
        "- Missing target-fit evidence remains inconclusive; it never creates a missed-opportunity alert.",
        "- A component reservation is justified only with an explicit reason.",
        "- Unselected useful recipes are review signals, not confirmed errors.", "",
        "## Decision samples", "",
    ]
    shown = 0
    for observation in report.get("observations", []):
        for recipe in observation.get("recipes", []):
            lines.append(
                f"- row={observation.get('row_index')} player={observation.get('player_id')} "
                f"round={observation.get('round')} recipe={recipe.get('item_id')} "
                f"status={recipe.get('status')} target={recipe.get('best_target_uuid')} "
                f"fit={recipe.get('best_target_fit')}"
            )
            shown += 1
            if shown >= 50:
                lines.append("- Further decision samples omitted from this compact Markdown view.")
                break
        if shown >= 50:
            break
        for equip in observation.get("inventory_equip", []):
            lines.append(
                f"- row={observation.get('row_index')} player={observation.get('player_id')} "
                f"round={observation.get('round')} inventory_item={equip.get('item_id')} "
                f"status={equip.get('status')} target={equip.get('best_target_uuid')} "
                f"fit={equip.get('best_target_fit')}"
            )
            shown += 1
            if shown >= 50:
                lines.append("- Further decision samples omitted from this compact Markdown view.")
                break
        if shown >= 50:
            break
    if shown == 0:
        lines.append("- No decision-level opportunity could be established from the supplied evidence.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="JSONL decision-boundary audit")
    parser.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parents[1] / "data" / "itens.json")
    parser.add_argument("--output", type=Path, default=Path("reports/item_opportunity_audit.md"))
    args = parser.parse_args()
    try:
        records = [json.loads(line) for line in args.input.read_text(encoding="utf-8").splitlines() if line.strip()]
        catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(f"Could not read audit/catalog input: {exc}")
    report = audit_item_opportunities(records, catalog)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render_markdown(report), encoding="utf-8")
    print(f"Item opportunity audit: {report['decision_rows']} decisions | "
          f"useful={report['metrics'].get('useful_recipe_opportunities', 0)} | "
          f"inconclusive={report['metrics'].get('inconclusive_recipe_observations', 0)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
