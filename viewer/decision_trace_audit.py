"""End-to-end, read-only decision trace for PPO -> evidence -> outcome.

The Evaluator recommendation is retained as a diagnostic baseline only. It is
never copied into policy_input or treated as a PPO target.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any, Iterable

try:
    from viewer.strategy_provenance_audit import classify_strategy_provenance
except ImportError:
    from strategy_provenance_audit import classify_strategy_provenance

from semantic_observation import (
    SEMANTIC_DOMAIN_FEATURES,
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_STATE_CONTRACT_ID,
    SEMANTIC_STATE_CONTRACT_VERSION,
)

try:
    from viewer.partitioned_artifacts import connect_temporary_sqlite
except ImportError:
    from partitioned_artifacts import connect_temporary_sqlite
import json
import sqlite3
from datetime import datetime

TRACE_SCHEMA_VERSION = 7
EVIDENCE_DOMAINS = (
    "economy_and_progression",
    "board_bench_shop_and_unit_identity",
    "items_inventory_and_target_fit",
    "active_composition_and_core_units",
    "strategic_direction_and_pivot_references",
    "unit_priorities_and_opportunity_costs",
    "lineup_selection_entry_exit_and_deferred_units",
    "board_quality_and_positioning_evidence",
)


def _player(value: Any) -> int | None:
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    text = str(value or "")
    import re
    found = re.search(r"(?:Jogador\s*)?(\d+)", text, re.I)
    if not found:
        return None
    number = int(found.group(1))
    return number - 1 if "jogador" in text.casefold() else number


def _round(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        import re
        match = re.fullmatch(r"\s*(\d+)\s*-\s*(\d+)\s*", str(value or ""))
        if not match:
            return None
        stage, round_in_stage = (int(part) for part in match.groups())
        if stage < 1 or round_in_stage < 1:
            return None
        return round_in_stage if stage == 1 else 5 + (stage - 2) * 7 + (round_in_stage - 1)


def _identity(record: dict, default_match: Any = None) -> tuple | None:
    match = record.get("match_id") or default_match
    player = _player(record.get("player_id", record.get("player")))
    # Player round identifies this player's decision; the global Engine round
    # may advance between decisions for different seats.
    round_source = record.get("player_round")
    if round_source is None:
        round_source = record.get("round")
    round_value = _round(round_source)
    sequence = record.get("player_decision_sequence")
    engine_match = record.get("engine_match_id")
    if engine_match is None:
        engine_match = record.get("episode_id")
    snapshot_sequence = record.get("decision_sequence")
    if match is None or player is None or round_value is None or type(sequence) is not int or sequence < 0:
        return None
    if (engine_match is None) != (snapshot_sequence is None):
        return None
    if engine_match is not None and (
        isinstance(engine_match, bool)
        or not isinstance(engine_match, (int, str))
        or (isinstance(engine_match, str) and not engine_match.strip())
        or type(snapshot_sequence) is not int or snapshot_sequence < 0
    ):
        return None
    # The outer Viewer match scopes the Engine instance. Native episode and
    # global snapshot sequence prevent a reset/replayed player sequence from
    # colliding with an earlier decision in the same session.
    return (str(match), player, round_value, sequence,
            str(engine_match) if engine_match is not None else None,
            snapshot_sequence)


def _decode_outcome_rows(rows: Iterable[tuple[Any, str]]) -> list[tuple[Any, dict]]:
    """Decode each SQLite outcome payload once while preserving row order."""
    decoded = []
    for step, encoded_payload in rows:
        payload = json.loads(encoded_payload)
        if isinstance(payload, dict):
            decoded.append((step, payload))
    return decoded


def _timestamp_ms(value: Any) -> int | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return int(value)
    if isinstance(value, str) and value.strip():
        try:
            return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp() * 1000)
        except (ValueError, OverflowError):
            return None
    return None


def _present(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, (dict, list, tuple, str)):
        return bool(value)
    return True


NATIVE_EVIDENCE_FIELDS = {
    "economy_and_progression": (
        "economy", "gold", "level", "xp", "win_streak", "loss_streak",
        "gold_before_interest", "interest_if_resolved_now", "hp", "damage_taken",
    ),
    "board_bench_shop_and_unit_identity": (
        "board", "bench", "shop", "board_move_age", "shop_offer_revisions",
    ),
    "items_inventory_and_target_fit": (
        "items", "item_components", "item_inventory", "equipped_items",
        "item_component_catalog", "item_catalog_sha256", "pending_anvil_sequence",
        "pending_anvil_kind", "pending_anvil_options",
    ),
    "active_composition_and_core_units": (
        "composition", "active_composition",
        "strategic_state.active_composition_valid",
        "strategic_state.active_composition_id",
        "strategic_state.active_unit_ids",
        "strategic_state.active_core_unit_ids",
    ),
    "strategic_direction_and_pivot_references": (
        "strategic_state.direction_valid",
        "strategic_state.direction_identity",
        "strategic_state.direction_reference_unit_ids",
        "strategic_state.pivot_candidate_valid",
        "strategic_state.pivot_candidate_identity",
        "strategic_state.pivot_reference_unit_ids",
        "strategic_state.pivot_target_composition_identity",
    ),
    "unit_priorities_and_opportunity_costs": (
        "unit_priorities", "opportunity_cost", "priority",
        "strategic_state.planner_outputs_valid",
        "strategic_state.unit_priorities",
        "strategic_state.opportunity_cost_available",
        "strategic_state.opportunity_costs",
    ),
    "lineup_selection_entry_exit_and_deferred_units": (
        "lineup", "planned_units",
        "strategic_state.lineup_selected_unit_ids",
        "strategic_state.lineup_entry_unit_ids",
        "strategic_state.lineup_exit_unit_ids",
        "strategic_state.lineup_deferred_unit_ids",
    ),
    "board_quality_and_positioning_evidence": (
        "board_quality", "positioning", "board_score",
        "board_quality_score", "board_positional_score", "board_structural_score",
        "board_exposed_carries", "board_frontline_count",
        "board_isolated_frontline_count", "board_important_bench_units_unplayed",
        "board_frontline_lane_count", "board_exposed_main_carries",
        "board_fragile_frontline_count", "board_missing_frontline_count",
        "board_missing_backline_count", "board_active_trait_count",
        "board_strategic_fit_score", "board_unit_quality_score",
        "board_trait_coherence_score",
    ),
}


def _has_path(value: Any, path: str) -> bool:
    current = value
    for part in path.split("."):
        if not isinstance(current, dict) or part not in current:
            return False
        current = current[part]
    return True


def _semantic_numeric_row(semantic: Any) -> list:
    if not isinstance(semantic, dict):
        return []
    numeric = semantic.get("numeric")
    if not isinstance(numeric, (list, tuple)):
        return []
    if len(numeric) == 1 and isinstance(numeric[0], (list, tuple)):
        numeric = numeric[0]
    if not all(
        isinstance(value, (int, float)) and not isinstance(value, bool)
        for value in numeric
    ):
        return []
    return list(numeric)



def _unit_snapshot_index(state: Any) -> dict[str, list[dict]] | None:
    """Index native board/bench units by exact champion ID and retain native slots."""
    if not isinstance(state, dict):
        return None
    board, bench = state.get("board"), state.get("bench")
    if not isinstance(board, list) or not isinstance(bench, list):
        return None
    indexed: dict[str, list[dict]] = defaultdict(list)
    for area, values in (("board", board), ("bench", bench)):
        slot = 0
        for row in values:
            cells = row if isinstance(row, list) else [row]
            for unit in cells:
                if isinstance(unit, dict) and unit.get("occupied", True):
                    champion_id = unit.get("champion_id")
                    if champion_id is not None:
                        indexed[str(champion_id)].append({
                            "uuid": str(unit.get("uuid") or "").strip() or None,
                            "area": area,
                            "slot": slot,
                            "star": unit.get("star"),
                            "items": unit.get("items", unit.get("equipped_items")),
                        })
                slot += 1
    return dict(indexed)


def reconcile_unit_intent_execution(
    intention: dict, ppo_payload: dict
) -> dict:
    """Reconcile one planner intention against the selected/executed action and native delta.

    Planner intent is comparison evidence only. Missing snapshots or identities remain
    explicit; no unit position or continuity is synthesized.
    """
    champion_id = intention.get("champion_id")
    if champion_id is None:
        return {
            "status": "unit_identity_unavailable",
            "delta": "not_comparable",
            "delta_source": "none",
            "execution": "unconfirmed",
        }

    selected = str(
        ppo_payload.get("proposed_action")
        or ppo_payload.get("action")
        or ""
    ).upper()
    executed = str(ppo_payload.get("executed_action") or "").upper()
    source = str(ppo_payload.get("action_source") or "").casefold()
    execution_status = str(ppo_payload.get("execution_status") or "").casefold()
    forced = any(token in source or token in execution_status for token in ("forced", "fallback"))
    if forced:
        execution = "forced_or_fallback"
    elif selected and executed and selected != executed:
        execution = "selected_executed_mismatch"
    elif executed:
        execution = "policy_executed"
    else:
        execution = "execution_unconfirmed"

    before = _unit_snapshot_index(ppo_payload.get("state_before"))
    after = _unit_snapshot_index(ppo_payload.get("state_after"))
    if before is None or after is None:
        # Explicit unit_changes can ground an add/remove even when the full
        # snapshots are incomplete. Otherwise keep the legacy observation label
        # but expose snapshot_incomplete separately so it is never read as proof
        # that the action left state unchanged.
        changes = ppo_payload.get("unit_changes")
        changes = changes if isinstance(changes, dict) else {}
        key = str(champion_id)
        added = any(
            isinstance(item, dict) and str(item.get("champion_id")) == key
            for item in changes.get("added", [])
        )
        removed = any(
            isinstance(item, dict) and str(item.get("champion_id")) == key
            for item in changes.get("removed", [])
        )
        delta = "unit_added" if added else "unit_removed" if removed else "no_matching_add_or_remove_delta_observed"
        return {
            "status": "snapshot_incomplete",
            "delta": delta,
            "delta_source": "unit_changes" if added or removed else "none",
            "execution": execution,
        }

    key = str(champion_id)
    old_units = before.get(key, [])
    new_units = after.get(key, [])
    if len(new_units) > len(old_units):
        delta = "unit_added"
    elif len(new_units) < len(old_units):
        delta = "unit_removed"
    else:
        old_by_uuid = {item["uuid"]: item for item in old_units if item.get("uuid")}
        new_by_uuid = {item["uuid"]: item for item in new_units if item.get("uuid")}
        shared = set(old_by_uuid) & set(new_by_uuid)
        moved = any(
            old_by_uuid[uuid]["area"] != new_by_uuid[uuid]["area"]
            or old_by_uuid[uuid]["slot"] != new_by_uuid[uuid]["slot"]
            for uuid in shared
        )
        upgraded = any(
            old_by_uuid[uuid].get("star") != new_by_uuid[uuid].get("star")
            for uuid in shared
        )
        items_changed = any(
            old_by_uuid[uuid].get("items") != new_by_uuid[uuid].get("items")
            for uuid in shared
        )
        if moved:
            delta = "unit_moved"
        elif upgraded:
            delta = "unit_star_changed"
        elif items_changed:
            delta = "unit_items_changed"
        else:
            delta = "no_unit_delta_observed"
    return {
        "status": "delta_observed" if delta != "no_unit_delta_observed" else "no_unit_delta_observed",
        "delta": delta,
        "delta_source": "native_before_after_snapshot",
        "identity_quality": (
            "stable_uuid" if any(item.get("uuid") for item in old_units + new_units)
            else "champion_id_and_native_slot"
        ),
        "before_count": len(old_units),
        "after_count": len(new_units),
        "execution": execution,
    }


def _composition_availability(record: dict) -> str:
    status = str(record.get("availability_status") or "").strip().lower()
    reason = str(record.get("availability_reason") or record.get("stale_reason") or "").strip().casefold()
    legacy_no_active = reason in {
        "no active composition", "no_active_composition", "waiting for active composition"
    }
    if status in {"available", "stale", "not_evaluated"}:
        return status
    if record.get("stale") is True and legacy_no_active:
        return "not_evaluated"
    return "stale" if record.get("stale") is True else "available"


def _source_ref(artifact: str, record: dict, identity: tuple | None) -> dict:
    player_id = identity[1] if identity else None
    fallback_file = {
        "decision_context": "decision_context.manifest.json",
        "composition_diagnostics": "composition_diagnostics.jsonl",
        "player_log": f"player_{player_id + 1}_log.json" if isinstance(player_id, int) else None,
        "player_outcome": f"player_{player_id + 1}_log.json" if isinstance(player_id, int) else None,
    }.get(artifact)
    return {
        "artifact": artifact,
        "file": record.get("source_file") or fallback_file,
        "sequence_id": record.get("sequence_id"),
        "step": record.get("step"),
        "record_locator": record.get("source_reference") or (
            {"lookup": "match_id/player_id/round/player_decision_sequence"}
            if artifact == "decision_context" else None
        ),
        "identity": list(identity) if identity else None,
    }


def _semantic_action(value: Any) -> str | None:
    numeric = {
        1: "BUY_UNIT", 2: "BUY_XP", 3: "REROLL",
        4: "SELL_UNIT", 5: "DEPLOY_OR_MOVE", 6: "HOLD",
    }
    if isinstance(value, int) and not isinstance(value, bool):
        return numeric.get(value)
    raw = str(value or "").upper()
    aliases = {
        "BUY": "BUY_UNIT", "BUY_UNIT": "BUY_UNIT",
        "SELL": "SELL_UNIT", "SELL_UNIT": "SELL_UNIT",
        "BUY_XP": "BUY_XP", "BUY_EXPERIENCE": "BUY_XP",
        "REROLL": "REROLL", "REROLL_SHOP": "REROLL",
        "MOVE": "DEPLOY_OR_MOVE", "MOVE_BOARD": "DEPLOY_OR_MOVE",
        "MOVE_BENCH": "DEPLOY_OR_MOVE", "PASS": "HOLD", "HOLD": "HOLD",
    }
    return aliases.get(raw)



def _recurrent_memory_record(context_payload: dict, policy_output: dict, action_event: dict, identity: tuple | None) -> dict:
    """Expose compact GRU continuity metadata already captured by the Viewer.

    Hidden tensors are deliberately never serialized; only the existing contract,
    scope, size, norm and explicit reset reason are carried into the audit.
    """
    memory = context_payload.get("policy_memory")
    if not isinstance(memory, dict):
        memory = policy_output.get("policy_memory")
    diagnostics = action_event.get("policy_diagnostics")
    if not isinstance(diagnostics, dict):
        diagnostics = {}
    if not isinstance(memory, dict):
        memory = {
            "contract_id": diagnostics.get("policy_memory_contract"),
            "state_norm": diagnostics.get("policy_memory_state_norm"),
            "reset_reason": diagnostics.get("policy_memory_reset_reason"),
        }
    if not any(value is not None for value in memory.values()):
        return {"status": "unavailable", "reason": "memory_metadata_not_recorded"}
    contract_id = memory.get("contract_id")
    hidden_size = memory.get("hidden_size")
    state_norm = memory.get("state_norm")
    reset_reason = memory.get("reset_reason")
    if contract_id != "tft.ppo.gru-memory.v1":
        status = "incompatible"
    elif reset_reason:
        status = "reset"
    elif identity is None:
        status = "identity_unavailable"
    else:
        status = "continued"
    return {
        "status": status,
        "contract_id": contract_id,
        "version": memory.get("version"),
        "hidden_size": hidden_size,
        "state_scope": memory.get("state_scope"),
        "state_norm": state_norm,
        "reset_reason": reset_reason,
    }


def _temporal_outcome_summary(decision_round: int | None, decision_state: dict, outcomes: list[dict]) -> dict:
    """Summarize observed follow-up state by explicit temporal horizon.

    These are post-decision correlations, not causal attribution. Only compact
    fields already present in outcome/player logs are retained.
    """
    fields = ("hp", "gold", "level", "xp", "board_quality", "board_quality_score",
              "board_score", "placement", "damage_taken")
    before = {name: decision_state.get(name) for name in fields if decision_state.get(name) is not None}
    horizons = {"immediate": None, "next_round": None, "medium_term": None, "match_end": None}
    for outcome in outcomes:
        state = outcome.get("state_after") or (outcome.get("source_payload") or {}).get("state_after") or {}
        if not isinstance(state, dict):
            state = {}
        compact = {name: state.get(name) for name in fields if state.get(name) is not None}
        placement = outcome.get("placement", compact.get("placement"))
        round_value = _round(outcome.get("round"))
        distance = round_value - decision_round if round_value is not None and decision_round is not None else None
        horizon = ("match_end" if placement is not None or outcome.get("match_finished") is True
                   else "immediate" if distance == 0 else "next_round" if distance == 1
                   else "medium_term" if distance is not None and 2 <= distance <= 4
                   else None)
        if horizon is None or horizons[horizon] is not None:
            continue
        deltas = {}
        for name, value in compact.items():
            old = before.get(name)
            if isinstance(old, (int, float)) and not isinstance(old, bool) and isinstance(value, (int, float)) and not isinstance(value, bool):
                deltas[name] = value - old
        horizons[horizon] = {
            "status": "observed",
            "round": round_value,
            "round_distance": distance,
            "step": outcome.get("step"),
            "state_after": compact,
            "delta_from_decision_state": deltas,
            "placement": placement,
            "player_eliminated": outcome.get("player_eliminated"),
            "match_finished": outcome.get("match_finished"),
            "source_reference": outcome.get("source_reference"),
            "interpretation": "temporal_correlation_only_not_causality",
        }
    observed = [name for name, value in horizons.items() if value is not None]
    explicit_elimination = any(item.get("player_eliminated") is True for item in outcomes)
    explicit_finished = any(item.get("match_finished") is True or item.get("placement") is not None for item in outcomes)
    return {
        "status": "observed" if observed else "unobserved",
        "horizons": horizons,
        "coverage": {"observed": observed, "missing": [name for name, value in horizons.items() if value is None]},
        "terminal_status": "eliminated" if explicit_elimination else "match_finished" if explicit_finished else "window_incomplete" if not observed else "not_observed",
        "decision_state": before,
        "interpretation": "temporal_correlation_only_not_causality",
    }

def build_end_to_end_decision_trace(
    evaluator_audit: dict,
    decision_timeline: Iterable[dict],
    composition_records: Iterable[dict],
    outcome_timeline: Iterable[dict],
    *,
    decision_context_records: Iterable[dict] = (),
    match_id: str | None = None,
) -> dict:
    """Build per-policy-decision trace; never join on round alone.

    The evaluator audit has already validated exact context/action identity.
    Composition snapshots require exact engine/player/round/global-sequence/
    composition identity. Outcomes are temporal follow-up observations only.
    """
    db = connect_temporary_sqlite()
    db.execute("PRAGMA temp_store=FILE")
    db.execute("CREATE TABLE actions(k TEXT PRIMARY KEY, payload TEXT NOT NULL)")
    db.execute("CREATE TABLE compositions(k TEXT NOT NULL, payload TEXT NOT NULL)")
    db.execute("CREATE INDEX compositions_key ON compositions(k)")
    # Secondary identity index permits recognizing the explicit legacy sentinel
    # "no active composition" without weakening exact joins for real compositions.
    db.execute("CREATE TABLE compositions_by_decision(k TEXT NOT NULL, payload TEXT NOT NULL)")
    db.execute("CREATE INDEX compositions_by_decision_key ON compositions_by_decision(k)")
    db.execute("CREATE TABLE outcomes(k TEXT NOT NULL, step INTEGER, payload TEXT NOT NULL)")
    db.execute("CREATE INDEX outcomes_key ON outcomes(k, step)")
    db.execute("CREATE TABLE action_refs(k TEXT NOT NULL, payload TEXT NOT NULL)")
    db.execute("CREATE INDEX action_refs_key ON action_refs(k)")
    db.execute("CREATE TABLE contexts(k TEXT NOT NULL, payload TEXT NOT NULL)")
    db.execute("CREATE INDEX contexts_key ON contexts(k)")

    def encode(key: tuple) -> str:
        return json.dumps(list(key), ensure_ascii=False, separators=(",", ":"))

    action_counts: Counter[str] = Counter()
    for event in decision_timeline or ():
        if not isinstance(event, dict):
            continue
        key = _identity(event, match_id)
        if key is not None:
            db.execute(
                "INSERT INTO action_refs(k,payload) VALUES (?,?)",
                (encode(key), json.dumps(event, ensure_ascii=False, default=str)),
            )

    for snapshot in composition_records or ():
        if not isinstance(snapshot, dict):
            continue
        pid = _player(snapshot.get("player_id"))
        rnd = _round(snapshot.get("round"))
        sequence = snapshot.get("sequence")
        correlation = snapshot.get("correlation") if isinstance(snapshot.get("correlation"), dict) else {}
        engine_match = snapshot.get("engine_match_id", correlation.get("engine_match_id"))
        composition_id = str(snapshot.get("composition_id") or "")
        composition_version = snapshot.get("composition_version")
        if composition_version is None:
            composition_version = 0
        if pid is None or rnd is None or not isinstance(sequence, int) or engine_match is None:
            continue
        key = (str(engine_match), pid, rnd, sequence, composition_id, int(composition_version))
        payload = json.dumps(snapshot, ensure_ascii=False, default=str)
        db.execute("INSERT INTO compositions(k,payload) VALUES (?,?)", (encode(key), payload))
        db.execute("INSERT INTO compositions_by_decision(k,payload) VALUES (?,?)", (
            encode(key[:4]), payload
        ))

    for context in decision_context_records or ():
        if not isinstance(context, dict):
            continue
        key = _identity(context, match_id)
        if key is not None:
            db.execute("INSERT INTO contexts(k,payload) VALUES (?,?)", (
                encode(key), json.dumps(context, ensure_ascii=False, default=str)
            ))

    for outcome in outcome_timeline or ():
        if not isinstance(outcome, dict):
            continue
        player = _player(outcome.get("player_id", outcome.get("player")))
        round_value = _round(outcome.get("round"))
        outcome_match = outcome.get("match_id") or match_id
        outcome_engine_match = outcome.get("engine_match_id")
        if outcome_engine_match is None:
            outcome_engine_match = outcome.get("episode_id")
        if player is None or round_value is None or outcome_match is None:
            continue
        try:
            step = int(outcome.get("step"))
        except (TypeError, ValueError):
            step = None
        db.execute("INSERT INTO outcomes(k,step,payload) VALUES (?,?,?)", (
            encode((str(outcome_match), player, str(outcome_engine_match) if outcome_engine_match is not None else None)), step,
            json.dumps(outcome, ensure_ascii=False, default=str)
        ))
    db.commit()

    try:
        from viewer.integrated_audit import _new_disk_backed_records
        records = _new_disk_backed_records()
    except ImportError:
        try:
            from integrated_audit import _new_disk_backed_records
            records = _new_disk_backed_records()
        except ImportError:
            records = []

    statuses: Counter[str] = Counter()
    target_level_status_reasons: Counter[str] = Counter()
    evidence_counts: dict[str, Counter[str]] = defaultdict(Counter)
    by_player: dict[str, Counter[str]] = defaultdict(Counter)
    by_round: dict[str, Counter[str]] = defaultdict(Counter)
    action_types: dict[str, Counter[str]] = defaultdict(Counter)
    for source in evaluator_audit.get("records", ()):
        if not isinstance(source, dict):
            continue
        evaluator_identity = source.get("evaluator_identity") or {}
        engine_match_id = source.get("engine_match_id")
        if engine_match_id is None:
            engine_match_id = source.get("action_engine_match_id")
        if engine_match_id is None and isinstance(evaluator_identity, dict):
            engine_match_id = evaluator_identity.get("match_id")
        decision_sequence = source.get("decision_sequence")
        if decision_sequence is None:
            decision_sequence = source.get("action_decision_sequence")
        if decision_sequence is None and isinstance(evaluator_identity, dict):
            decision_sequence = evaluator_identity.get("sequence")
        identity = (
            source.get("match_id"), source.get("player_id"),
            source.get("round"), source.get("player_decision_sequence"),
            str(engine_match_id) if engine_match_id is not None else None,
            decision_sequence,
        )
        valid_identity = (
            identity[0] is not None and type(identity[1]) is int
            and type(identity[2]) is int and type(identity[3]) is int
            and ((identity[4] is None and identity[5] is None)
                 or (identity[4] is not None and type(identity[5]) is int))
        )
        key = tuple(str(value) if index == 0 else value for index, value in enumerate(identity)) if valid_identity else None
        action_status = source.get("action_match_status") or "unavailable"
        identity_scope = source.get("identity_scope") or (
            "native-v2" if valid_identity and identity[4] is not None else "legacy-v1"
        )
        if not valid_identity:
            action_status = "identity_unavailable"
        elif identity_scope != "native-v2":
            action_status = "legacy_identity_unverified"
        action_rows = db.execute(
            "SELECT payload FROM action_refs WHERE k=?", (encode(key),)
        ).fetchall() if key and action_status == "matched" else []
        source_engine_instance = source.get("engine_instance_id")
        if action_status == "matched" and source_engine_instance is not None and action_rows:
            decoded_rows = [(row, json.loads(row[0])) for row in action_rows]
            matching_rows = [
                row for row, payload in decoded_rows
                if payload.get("engine_instance_id") == source_engine_instance
            ]
            if matching_rows:
                action_rows = matching_rows
            elif len(action_rows) == 1 and decoded_rows[0][1].get("engine_instance_id") is None:
                # Legacy action logs lack this optional field; the Viewer
                # session + episode + global sequence still scope the join.
                pass
            else:
                action_rows = []
                action_status = (
                    "engine_instance_mismatch"
                    if all(payload.get("engine_instance_id") is not None for _, payload in decoded_rows)
                    else "ambiguous_action_reference"
                )
        action_event = json.loads(action_rows[0][0]) if len(action_rows) == 1 else {}
        if action_status == "matched" and not action_rows:
            action_status = "action_reference_missing"
        elif action_status == "matched" and len(action_rows) > 1:
            action_status = "ambiguous_action_reference"

        context_rows = db.execute(
            "SELECT payload FROM contexts WHERE k=?", (encode(key),)
        ).fetchall() if key else []
        context_instance_status = None
        if source_engine_instance is not None and context_rows:
            decoded_context_rows = [(row, json.loads(row[0])) for row in context_rows]
            matching_context_rows = [
                row for row, payload in decoded_context_rows
                if payload.get("engine_instance_id") == source_engine_instance
            ]
            if matching_context_rows:
                context_rows = matching_context_rows
            elif len(context_rows) == 1 and decoded_context_rows[0][1].get("engine_instance_id") is None:
                # Legacy context schema did not carry this optional field.
                pass
            else:
                context_rows = []
                context_instance_status = (
                    "engine_instance_mismatch"
                    if all(payload.get("engine_instance_id") is not None for _, payload in decoded_context_rows)
                    else "ambiguous"
                )
        context_payload = json.loads(context_rows[0][0]) if len(context_rows) == 1 else {}
        context_delivery = context_payload.get("evaluator_input_delivery") or source.get("evaluator_input_delivery") or {}
        delivery = context_delivery.get("status") or "unavailable"
        context = action_event.get("decision_context") or {}
        policy_input = context_payload.get("policy_input") or {}
        semantic = policy_input.get("semantic_state") or {}
        native_state = context_payload.get("native_player_state") or {}
        policy_output = context_payload.get("policy_output") or action_event.get("policy_diagnostics") or {}
        if not isinstance(policy_output, dict):
            policy_output = {}
        composition_plan_context = context_payload.get("composition_plan_context") or policy_output.get("composition_plan_context") or {}
        strategy_decision = context_payload.get("ppo_strategy_decision") or policy_output.get("strategy_decision") or {}
        hierarchical_policy_input = policy_input.get("hierarchical") or {}
        if not isinstance(semantic, dict):
            semantic = {}
        if not isinstance(composition_plan_context, dict):
            composition_plan_context = {}
        if not isinstance(strategy_decision, dict):
            strategy_decision = {}
        if not isinstance(hierarchical_policy_input, dict):
            hierarchical_policy_input = {}
        semantic_row = _semantic_numeric_row(semantic)
        semantic_contract_id = (
            context_payload.get("policy_semantic_contract_id")
            or semantic.get("contract_id")
        )
        semantic_contract_version = context_payload.get("policy_semantic_contract_version")
        semantic_numeric_dim = context_payload.get("policy_semantic_numeric_dim")
        semantic_input_valid = (
            semantic_contract_id == SEMANTIC_STATE_CONTRACT_ID
            and semantic_contract_version == SEMANTIC_STATE_CONTRACT_VERSION
            and semantic_numeric_dim == SEMANTIC_NUMERIC_DIM
            and len(semantic_row) == SEMANTIC_NUMERIC_DIM
        )
        semantic_input = {
            "valid": semantic_input_valid,
            "contract_id": semantic_contract_id,
            "contract_version": semantic_contract_version,
            "numeric_dim_declared": semantic_numeric_dim,
            "numeric_dim_observed": len(semantic_row),
            "contract_hash": semantic.get("contract_hash"),
        }
        plan_composition = composition_plan_context.get("composition") or {}
        plan_target_level = composition_plan_context.get("target_level") or {}
        plan_delivery = composition_plan_context.get("policy_delivery") or {}
        plan_status = (
            "available" if plan_composition.get("status") == "available"
            else "stale" if plan_composition.get("status") == "stale"
            else "unavailable"
        )
        target_level_status = str(plan_target_level.get("status") or "unavailable")
        strategy_active = strategy_decision.get("active_strategy")
        strategy_status = (
            "available" if isinstance(strategy_active, str) and strategy_active
            else "unavailable"
        )
        domains = {}
        for domain in EVIDENCE_DOMAINS:
            native_fields = [
                field for field in NATIVE_EVIDENCE_FIELDS[domain]
                if _has_path(native_state, field)
            ]
            semantic_features = list(SEMANTIC_DOMAIN_FEATURES.get(domain, ()))
            semantic_encoded = semantic_input_valid and bool(semantic_features)
            if native_fields and semantic_encoded:
                status = "present"
            elif native_fields:
                status = "native_only"
            elif semantic_encoded:
                status = "semantic_only"
            else:
                status = "not_observable" if delivery == "delivered" else "delivery_unavailable"
            domains[domain] = {
                "status": status,
                "fields": native_fields,
                "native_fields": native_fields,
                "semantic_features": semantic_features,
                "semantic_encoded": semantic_encoded,
            }

        shadow_context = context_payload.get("shadow_evaluator_at_decision")
        diagnostic_identity = (
            shadow_context.get("diagnostic_identity")
            if isinstance(shadow_context, dict) else None
        )
        if not isinstance(diagnostic_identity, dict):
            diagnostic_identity = source.get("diagnostic_identity")
        if not isinstance(diagnostic_identity, dict):
            diagnostic_identity = {}
        engine_match = diagnostic_identity.get("engine_match_id")
        if engine_match is None:
            engine_match = identity[4] if valid_identity else action_event.get("engine_match_id")
        composition_sequence = diagnostic_identity.get("global_sequence")
        composition_player = diagnostic_identity.get("player_id", key[1] if key else None)
        composition_round = diagnostic_identity.get("round", key[2] if key else None)
        composition_id = diagnostic_identity.get("composition_id")
        if composition_id is None:
            composition_id = action_event.get("composition_id")
        composition_version = diagnostic_identity.get("composition_version")
        if composition_version is None:
            composition_version = action_event.get("composition_version")
        composition_matches = []
        composition_status = "identity_unavailable"
        if (
            key and engine_match is not None
            and type(composition_sequence) is int
            and type(composition_player) is int
            and type(composition_round) is int
        ):
            comp_key = (
                str(engine_match), composition_player, composition_round,
                composition_sequence, str(composition_id or ""),
                int(composition_version or 0),
            )
            composition_matches = [
                json.loads(row[0]) for row in db.execute(
                    "SELECT payload FROM compositions WHERE k=?", (encode(comp_key),)
                )
            ]
            if not composition_matches:
                # A no-active-composition snapshot intentionally has no composition
                # identity. Correlate that sentinel by the full decision identity
                # (engine/player/round/global sequence), never by round alone.
                decision_rows = [
                    json.loads(row[0]) for row in db.execute(
                        "SELECT payload FROM compositions_by_decision WHERE k=?",
                        (encode(comp_key[:4]),),
                    )
                ]
                composition_matches = [
                    item for item in decision_rows
                    if not str(item.get("composition_id") or "").strip()
                    and int(item.get("composition_version") or 0) == 0
                    and _composition_availability(item) == "not_evaluated"
                ]
            if len(composition_matches) > 1:
                composition_status = "ambiguous"
            elif not composition_matches:
                composition_status = "unmatched"
            else:
                availability = _composition_availability(composition_matches[0])
                if availability == "not_evaluated":
                    composition_status = "not_evaluated"
                elif availability == "stale":
                    composition_status = "stale"
                elif (
                    _timestamp_ms(context_payload.get("timestamp")) is not None
                    and _timestamp_ms(
                        composition_matches[0].get("timestamp_unix_ms")
                        or composition_matches[0].get("timestamp")
                    ) is not None
                    and abs(
                        _timestamp_ms(context_payload.get("timestamp"))
                        - _timestamp_ms(
                            composition_matches[0].get("timestamp_unix_ms")
                            or composition_matches[0].get("timestamp")
                        )
                    ) > 30_000
                ):
                    composition_status = "out_of_window"
                else:
                    composition_status = "matched"

        outcome_matches = []
        outcome_status = "identity_unavailable"
        if key and action_event:
            action_step = action_event.get("step")
            outcome_predicate = "step > ?" if isinstance(action_step, int) else "step IS NOT NULL"
            outcome_params = (encode((key[0], key[1], key[4])), action_step) if isinstance(action_step, int) else (encode((key[0], key[1], key[4])),)
            rows = db.execute(
                f"SELECT step,payload FROM outcomes WHERE k=? AND {outcome_predicate} ORDER BY step",
                outcome_params,
            ).fetchall()
            decoded_rows = _decode_outcome_rows(rows)
            if decoded_rows:
                earliest_step = decoded_rows[0][0]
                earliest_candidates = [payload for step, payload in decoded_rows if step == earliest_step]
                if len(earliest_candidates) > 1:
                    outcome_status = "ambiguous"
                    outcome_matches = []
                else:
                    outcome_matches = [payload for _, payload in decoded_rows]
                    outcome_status = "temporally_linked"
            else:
                outcome_status = "unmatched"
        elif key:
            outcome_status = "identity_unavailable"

        source_evidence = (
            (composition_matches[0].get("diagnostics") or {}).get("evidence") or {}
            if len(composition_matches) == 1 else {}
        )
        evidence_source_names = {
            "economy_and_progression": "economy",
            "board_bench_shop_and_unit_identity": "board",
            "items_inventory_and_target_fit": "items",
        }
        for domain, source_name in evidence_source_names.items():
            evidence_record = source_evidence.get(source_name) or {}
            metadata = evidence_record.get("metadata") or {} if isinstance(evidence_record, dict) else {}
            quality = metadata.get("quality_name") or metadata.get("quality")
            domains[domain]["evaluator_source"] = {
                "status": (
                    "present" if metadata.get("available") is True
                    else "stale" if str(quality).lower() == "stale"
                    else "unavailable" if metadata else "not_observable"
                ),
                "available": metadata.get("available"),
                "quality": quality,
                "source": metadata.get("source") or metadata.get("producer"),
            }
        composition_record = composition_matches[0] if len(composition_matches) == 1 else {}
        planner_diagnostics = composition_record.get("diagnostics") or {}
        domains["unit_priorities_and_opportunity_costs"]["evaluator_source"] = {
            "status": "present" if _present(planner_diagnostics.get("unit_intentions")) else "not_observable",
            "available": _present(planner_diagnostics.get("unit_intentions")),
            "quality": None,
            "source": "unit_intentions",
        }
        domains["lineup_selection_entry_exit_and_deferred_units"]["evaluator_source"] = {
            "status": "present" if _present(planner_diagnostics.get("lineup_plan")) else "not_observable",
            "available": _present(planner_diagnostics.get("lineup_plan")),
            "quality": (planner_diagnostics.get("lineup_plan") or {}).get("quality") if isinstance(planner_diagnostics.get("lineup_plan"), dict) else None,
            "source": "lineup_plan",
        }

        ppo_semantic = _semantic_action(
            policy_output.get("action_name")
            or policy_output.get("action")
            or source.get("action_name")
            or action_event.get("action_name")
        )
        evaluator_comparisons = {}
        for label in ("baseline", "contextual"):
            recommendation = source.get(label) or {}
            recommended = _semantic_action(recommendation.get("recommended_action"))
            is_stale = (
                source.get("evaluator_status") == "stale"
                or recommendation.get("stale") is True
                or source.get(f"{label}_status") == "stale"
            )
            evaluator_comparisons[label] = (
                "stale" if is_stale
                else "unavailable" if ppo_semantic is None or recommended is None
                else "match" if ppo_semantic == recommended else "divergence"
            )
        evaluator = {
            "status": source.get("evaluator_status", "unavailable"),
            "reason": source.get("evaluator_reason"),
            "identity": source.get("evaluator_identity"),
            "baseline": source.get("baseline"),
            "contextual": source.get("contextual"),
            "comparisons": evaluator_comparisons,
            "recommendation_is_diagnostic_only": True,
            "recommendation_output_passed_to_policy": (
                source.get("recommendation_output_passed_to_policy")
                if source.get("recommendation_output_passed_to_policy") is not None
                else context_delivery.get("recommendation_output_passed_to_policy")
            ),
        }
        engine_match_id_output = action_event.get("engine_match_id")
        if engine_match_id_output is None:
            engine_match_id_output = context_payload.get("engine_match_id")
        if engine_match_id_output is None:
            engine_match_id_output = context_payload.get("episode_id")
        if engine_match_id_output is None:
            engine_match_id_output = identity[4]
        if isinstance(engine_match_id_output, str) and engine_match_id_output.isdigit():
            engine_match_id_output = int(engine_match_id_output)

        controller_economic = (
            composition_record.get("economic_controller_decision")
            or planner_diagnostics.get("economic_controller_decision")
        )
        controller_planner = (
            composition_record.get("strategic_planner_decision")
            or planner_diagnostics.get("strategic_planner_decision")
        )
        controller_shadow = {
            "status": (
                "available" if isinstance(controller_economic, dict) or isinstance(controller_planner, dict)
                else "unavailable"
            ),
            "economic_controller_decision": controller_economic,
            "strategic_planner_decision": controller_planner,
            "source": "composition_diagnostics",
            "passed_to_ppo": False,
        }
        action_source_payload = action_event.get("source_payload")
        if not isinstance(action_source_payload, dict):
            action_source_payload = action_event.get("payload")
        action_reward_audit = action_event.get("reward_audit")
        if not isinstance(action_reward_audit, dict) and isinstance(action_source_payload, dict):
            action_reward_audit = action_source_payload.get("reward_audit")
        trace = {
            "trace_schema_version": TRACE_SCHEMA_VERSION,
            "identity": {
                "match_id": identity[0], "player_id": identity[1],
                "round": identity[2], "stage": context_payload.get("stage") or action_event.get("stage"),
                "player_decision_sequence": identity[3],
                "engine_match_id": engine_match_id_output,
                "decision_sequence": identity[5],
                "engine_instance_id": (
                    context_payload.get("engine_instance_id")
                    or action_event.get("engine_instance_id")
                    or source.get("engine_instance_id")
                ),
                "step": action_event.get("step"),
                "composition_id": composition_id,
                "composition_version": composition_version,
                "timestamp": action_event.get("timestamp"),
                "decision_id": action_event.get("decision_id"),
            } if valid_identity else None,
            "status": {
                "action_context": action_status,
                "evaluator": evaluator["status"],
                "composition": composition_status,
                "plan": plan_status,
                "target_level": target_level_status,
                "strategy": strategy_status,
                "controller_shadow": controller_shadow["status"],
                "outcome": outcome_status,
            },
            "ppo": {
                "action": (
                    policy_output.get("action_name")
                    or source.get("action_name")
                    or action_event.get("action_name")
                ),
                "proposed_action": policy_output.get("action_name") or policy_output.get("action"),
                "executed_action": action_event.get("action_name"),
                "execution_status": policy_output.get("status") or (
                    (action_event.get("policy_diagnostics") or {}).get("status")
                    if isinstance(action_event.get("policy_diagnostics"), dict) else None
                ),
                "action_source": source.get("action_source"),
                "policy_input": policy_input,
                "semantic_input": semantic_input,
                "hierarchical_policy_input": hierarchical_policy_input,
                "strategy_decision": strategy_decision,
                "strategy_provenance": classify_strategy_provenance(
                    strategy_decision,
                    strategy_decision.get("head_identity") if isinstance(strategy_decision.get("head_identity"), dict) else {
                        "match_id": identity[0] if valid_identity else None,
                        "player_id": identity[1] if valid_identity else None,
                        "round": identity[2] if valid_identity else None,
                        "player_decision_sequence": identity[3] if valid_identity else None,
                        "engine_instance_id": (
                            context_payload.get("engine_instance_id")
                            or action_event.get("engine_instance_id")
                            or source.get("engine_instance_id")
                        ),
                    },
                    _recurrent_memory_record(context_payload, policy_output, action_event, identity),
                ),
                "composition_plan": composition_plan_context,
                "policy_output": policy_output,
                "policy_diagnostics": action_event.get("policy_diagnostics") or {},
                "recurrent_memory": _recurrent_memory_record(
                    context_payload, policy_output, action_event, identity
                ),
                "unit_intent": {
                    "source": "ppo_sampled_action_and_native_semantic_state",
                    "diagnostics": (
                        policy_output.get("unit_intent_diagnostics")
                        or (action_event.get("policy_diagnostics") or {}).get("unit_intent_diagnostics")
                    ),
                    "comparison": (
                        policy_output.get("unit_intent_comparison")
                        or (action_event.get("policy_diagnostics") or {}).get("unit_intent_comparison")
                    ),
                },
                "state_before": action_event.get("state_before"),
                "state_after": action_event.get("state_after"),
                "strategy_context_native_facts": {
                    "source": "native_player_state",
                    "identity": {
                        "match_id": context_payload.get("match_id"),
                        "player_id": context_payload.get("player_id"),
                        "player_decision_sequence": context_payload.get("player_decision_sequence"),
                        "engine_instance_id": context_payload.get("engine_instance_id"),
                        "engine_match_id": context_payload.get("engine_match_id"),
                        "decision_sequence": context_payload.get("decision_sequence"),
                        "engine_round": context_payload.get("round"),
                        "player_round": context_payload.get("player_round"),
                    },
                    "hp": native_state.get("hp"),
                    "win_streak": native_state.get("win_streak"),
                    "loss_streak": native_state.get("loss_streak"),
                },
                "unit_changes": action_event.get("unit_changes") or {},
                "economic_diagnostics": action_event.get("economic_diagnostics") or {},
                "legal_action_audit": action_event.get("legal_action_audit") or {},
                "economy_context": {
                    name: native_state.get(name)
                    for name in (
                        "gold", "level", "xp", "win_streak", "loss_streak",
                        "gold_before_interest", "interest_if_resolved_now",
                    )
                },
                "reward_components": action_event.get("reward_components"),
                "reward_trace": (
                    action_reward_audit.get("player_reward", {}).get("reward_trace")
                    if isinstance(action_reward_audit, dict)
                    and isinstance(action_reward_audit.get("player_reward"), dict)
                    else None
                ),
                "opportunity_cost_evidence": {
                    "available": (
                        (native_state.get("strategic_state") or {}).get("opportunity_cost_available")
                        if isinstance(native_state.get("strategic_state"), dict) else None
                    ),
                    "items": (
                        (native_state.get("strategic_state") or {}).get("opportunity_costs")
                        if isinstance(native_state.get("strategic_state"), dict) else None
                    ),
                },
                "plan_delivery": plan_delivery,
            },
            "evaluator": evaluator,
            "controller_shadow": controller_shadow,
            "evaluator_evidence_delivery": {
                "status": delivery,
                "domains": domains,
                "semantic_input": semantic_input,
                "native_provenance": context_payload.get("native_provenance"),
                "semantic_state_hashes": semantic.get("hashes"),
                "context_record_status": (
                    context_instance_status or (
                        "matched" if len(context_rows) == 1
                        else "ambiguous" if len(context_rows) > 1
                        else "unmatched"
                    )
                ),
            },
            "composition_evidence": composition_matches[0] if len(composition_matches) == 1 else None,
            "outcomes": outcome_matches[:1],
            "temporal_outcomes": _temporal_outcome_summary(
                identity[2] if valid_identity else None,
                (context_payload.get("native_player_state") or action_event.get("state_before") or {})
                if isinstance(context_payload, dict) and isinstance(action_event, dict) else {},
                outcome_matches,
            ),
            "evidence_references": [
                _source_ref("decision_context", context_payload, key) if context_payload else None,
                _source_ref("player_log", action_event, key) if action_event else None,
                *([_source_ref("composition_diagnostics", composition_matches[0], key)] if len(composition_matches) == 1 else []),
                *[_source_ref("player_outcome", item, key) for item in outcome_matches],
            ],
            "interpretation": {
                "outcome_relation": "temporal_correlation_only_not_causality",
                "evaluator_role": "baseline_reference_not_policy_target",
            },
        }
        trace["evidence_references"] = [item for item in trace["evidence_references"] if item]
        records.append(trace)
        statuses[action_status] += 1
        statuses["context_" + ("matched" if len(context_rows) == 1 else "ambiguous" if len(context_rows) > 1 else "unmatched")] += 1
        statuses[composition_status] += 1
        statuses[plan_status] += 1
        statuses["target_level_" + target_level_status] += 1
        target_level_record = composition_plan_context.get("target_level")
        if not isinstance(target_level_record, dict):
            target_level_record = {}
        target_level_reason = (
            target_level_record.get("reason")
            or target_level_record.get("revision_reason")
            or target_level_record.get("stale_reason")
            or target_level_record.get("availability_reason")
            or "reason_unavailable"
        )
        target_level_status_reasons[
            str(target_level_status) + ":" + str(target_level_reason)
        ] += 1
        statuses["strategy_" + strategy_status] += 1
        statuses["controller_shadow_" + controller_shadow["status"]] += 1
        statuses[outcome_status] += 1
        player_label = str(identity[1]) if valid_identity else "unknown"
        round_label = str(identity[2]) if valid_identity else "unknown"
        by_player[player_label][action_status] += 1
        by_round[round_label][action_status] += 1
        action_label = str(trace["ppo"]["action"] or "UNKNOWN")
        action_types[action_label][action_status] += 1
        for comparison_name, comparison_status in evaluator_comparisons.items():
            metric = f"{comparison_name}_{comparison_status}"
            by_player[player_label][metric] += 1
            by_round[round_label][metric] += 1
            action_types[action_label][metric] += 1
        for domain, item in domains.items():
            evidence_counts[domain][item["status"]] += 1

    strategy_counts: Counter[str] = Counter()
    strategy_transitions: Counter[str] = Counter()
    strategy_provenance_counts: Counter[str] = Counter()
    strategy_by_player: dict[str, Counter[str]] = defaultdict(Counter)
    plan_counts: Counter[str] = Counter()
    plan_revisions: Counter[str] = Counter()
    plan_by_player: dict[str, Counter[str]] = defaultdict(Counter)
    memory_counts: Counter[str] = Counter()
    memory_reset_reasons: Counter[str] = Counter()
    memory_by_player: dict[str, Counter[str]] = defaultdict(Counter)
    unit_intent_counts: Counter[str] = Counter()
    for record in records:
        identity = record.get("identity") or {}
        player_label = str(identity.get("player_id", "unknown"))
        ppo_record = record.get("ppo") or {}
        strategy = ppo_record.get("strategy_decision") or {}
        strategy_provenance = ppo_record.get("strategy_provenance") or {}
        strategy_provenance_counts[
            str(strategy_provenance.get("kind") or "inconclusive")
            + ":" + str(strategy_provenance.get("status") or "inconclusive")
        ] += 1
        active = strategy.get("active_strategy")
        if isinstance(active, str) and active:
            strategy_counts[active] += 1
            strategy_by_player[player_label][active] += 1
        if strategy.get("decision_valid") is True:
            strategy_transitions["decision_boundaries"] += 1
            strategy_by_player[player_label]["decision_boundaries"] += 1
        if strategy.get("transition") is True:
            strategy_transitions["strategy_switches"] += 1
            strategy_by_player[player_label]["strategy_switches"] += 1
        reason = strategy.get("boundary_reason")
        if isinstance(reason, str) and reason and reason != "none":
            strategy_transitions["boundary:" + reason] += 1
        memory = ppo_record.get("recurrent_memory") or {}
        memory_status = str(memory.get("status") or "unavailable")
        memory_counts[memory_status] += 1
        memory_by_player[player_label][memory_status] += 1
        if memory.get("reset_reason"):
            reason_label = str(memory["reset_reason"])
            memory_reset_reasons[reason_label] += 1
            memory_by_player[player_label]["resets"] += 1
        unit_intent = ppo_record.get("unit_intent") or {}
        intent_diagnostics = unit_intent.get("diagnostics")
        intent_comparison = unit_intent.get("comparison")
        unit_intent_counts["diagnostics_available" if isinstance(intent_diagnostics, dict) else "diagnostics_unavailable"] += 1
        unit_intent_counts["comparison_available" if isinstance(intent_comparison, dict) else "comparison_unavailable"] += 1
        if isinstance(intent_diagnostics, dict):
            unit_intent_counts["ppo_action_grounded"] += 1
        plan = ppo_record.get("composition_plan") or {}
        composition = plan.get("composition") or {}
        target = plan.get("target_level") or {}
        delivery = plan.get("policy_delivery") or {}
        plan_counts["composition_" + str(composition.get("status") or "unavailable")] += 1
        plan_counts["target_level_" + str(target.get("status") or "unavailable")] += 1
        if delivery.get("composition_validity_in_semantic_encoder") is True:
            plan_counts["composition_validity_delivered_to_policy"] += 1
        if delivery.get("composition_membership_in_semantic_encoder") is True:
            plan_counts["composition_membership_delivered_to_policy"] += 1
        if delivery.get("composition_identity_in_policy_input") is True:
            plan_counts["composition_identity_delivered_to_policy"] += 1
        if delivery.get("target_level_in_semantic_encoder") is True:
            plan_counts["target_level_delivered_to_policy"] += 1
        previous_target = target.get("previous")
        selected_target = target.get("selected")
        if (
            type(previous_target) is int and type(selected_target) is int
            and previous_target > 0 and selected_target > 0
            and previous_target != selected_target
        ):
            plan_revisions[str(target.get("revision_reason") or target.get("reason") or "reason_unavailable")] += 1
            plan_by_player[player_label]["target_level_revisions"] += 1
        if composition.get("status") == "available":
            plan_by_player[player_label]["composition_observations"] += 1
        if target.get("status") == "available":
            plan_by_player[player_label]["target_level_observations"] += 1

    plan_transitions: Counter[str] = Counter()
    plan_records_by_player: dict[tuple, list[dict]] = defaultdict(list)
    for record in records:
        identity = record.get("identity") or {}
        sequence = identity.get("player_decision_sequence")
        if type(sequence) is not int:
            continue
        if not identity.get("engine_instance_id") or identity.get("engine_match_id") is None:
            plan_transitions["identity_unavailable"] += 1
            continue
        player_key = (
            identity.get("match_id"), identity.get("engine_instance_id"),
            identity.get("engine_match_id"), identity.get("player_id"),
        )
        plan_records_by_player[player_key].append(record)
    for player_key, player_records in plan_records_by_player.items():
        ordered = sorted(
            player_records,
            key=lambda item: (item.get("identity") or {}).get("player_decision_sequence", -1),
        )
        player_label = str(player_key[3])
        for previous_record, current_record in zip(ordered, ordered[1:]):
            previous_identity = previous_record.get("identity") or {}
            current_identity = current_record.get("identity") or {}
            if current_identity.get("player_decision_sequence") != previous_identity.get("player_decision_sequence", -2) + 1:
                plan_transitions["continuity_gap"] += 1
                plan_by_player[player_label]["continuity_gaps"] += 1
                continue
            previous_plan = (previous_record.get("ppo") or {}).get("composition_plan") or {}
            current_plan = (current_record.get("ppo") or {}).get("composition_plan") or {}
            previous_composition = previous_plan.get("composition") or {}
            current_composition = current_plan.get("composition") or {}
            previous_target = (previous_plan.get("target_level") or {}).get("selected")
            current_target = (current_plan.get("target_level") or {}).get("selected")
            if (
                previous_composition.get("status") == "available"
                and current_composition.get("status") == "available"
                and (
                    previous_composition.get("identity") != current_composition.get("identity")
                    or previous_composition.get("version") != current_composition.get("version")
                )
            ):
                plan_transitions["composition_plan_changes"] += 1
                plan_by_player[player_label]["composition_plan_changes"] += 1
            if (
                type(previous_target) is int and type(current_target) is int
                and previous_target != current_target
            ):
                plan_transitions["target_level_changes_between_decisions"] += 1
                plan_by_player[player_label]["target_level_changes_between_decisions"] += 1

    # Exact, read-only composition-intent -> PPO-action correlations.
    composition_intent_rows: list[dict] = []
    composition_intent_counts: Counter[str] = Counter()
    composition_intent_action_counts: dict[str, Counter[str]] = defaultdict(Counter)
    composition_intent_status_counts: Counter[str] = Counter()
    for trace_record in records:
        trace_status = trace_record.get("status") or {}
        if trace_status.get("action_context") != "matched":
            composition_intent_status_counts["action_not_exactly_matched"] += 1
            continue
        if trace_status.get("composition") != "matched":
            composition_intent_status_counts["composition_not_exactly_matched"] += 1
            continue
        composition_payload = trace_record.get("composition_evidence")
        if not isinstance(composition_payload, dict):
            composition_intent_status_counts["composition_payload_missing"] += 1
            continue
        composition_diagnostics = composition_payload.get("diagnostics") or {}
        unit_intentions = composition_diagnostics.get("unit_intentions")
        if not isinstance(unit_intentions, list):
            composition_intent_status_counts["unit_intentions_unavailable"] += 1
            continue
        ppo_payload = trace_record.get("ppo") or {}
        action_name = str(ppo_payload.get("executed_action") or ppo_payload.get("action") or "UNKNOWN").upper()
        identity = trace_record.get("identity") or {}
        reward_components = ppo_payload.get("reward_components")
        action_reward = reward_components.get("action") if isinstance(reward_components, dict) else None
        valid_intentions = [item for item in unit_intentions if isinstance(item, dict)]
        if not valid_intentions:
            composition_intent_status_counts["no_unit_intentions"] += 1
            continue
        composition_intent_status_counts["exact_decision_with_unit_intentions"] += 1
        for intention in valid_intentions:
            intent_name = str(intention.get("intent") or "UNKNOWN").upper()
            champion_id = intention.get("champion_id")
            champion_key = str(champion_id) if champion_id is not None else None
            if action_name == "BUY":
                action_relation = "purchase_action"
            elif action_name in {"REROLL", "REROLL_SHOP"}:
                action_relation = "shop_refresh_no_direct_unit_selection"
            elif action_name in {"BUY_XP", "BUY_EXPERIENCE"}:
                action_relation = "experience_action_no_direct_unit_selection"
            elif action_name in {"MOVE_BENCH", "MOVE_BOARD", "DEPLOY_OR_MOVE"}:
                action_relation = "board_or_bench_action"
            elif action_name in {"SELL", "SELL_UNIT"}:
                action_relation = "sale_action"
            elif action_name in {"PASS", "HOLD"}:
                action_relation = "no_direct_unit_action"
            else:
                action_relation = "action_relation_unknown"
            reconciliation = reconcile_unit_intent_execution(intention, ppo_payload)
            observed_change = reconciliation["delta"]
            composition_intent_counts[intent_name] += 1
            composition_intent_action_counts[intent_name][action_name] += 1
            composition_intent_rows.append({
                "player_id": identity.get("player_id"), "round": identity.get("round"),
                "player_decision_sequence": identity.get("player_decision_sequence"),
                "composition_id": identity.get("composition_id"),
                "composition_version": identity.get("composition_version"),
                "champion_id": champion_id, "intent": intent_name,
                "relation": intention.get("relation"),
                "copies_owned": intention.get("copies_owned"),
                "highest_star": intention.get("highest_star"),
                "target_star": intention.get("target_star"),
                "action": action_name, "action_relation": action_relation,
                "observed_unit_change": observed_change,
                "reconciliation_status": reconciliation["status"],
                "delta_source": reconciliation["delta_source"],
                "identity_quality": reconciliation.get("identity_quality"),
                "before_count": reconciliation.get("before_count"),
                "after_count": reconciliation.get("after_count"),
                "execution_classification": reconciliation["execution"],
                "action_reward": action_reward,
                "interpretation": "exact_decision_correlation_not_causality",
            })
    composition_intent_metrics = {
        "intent_observation_count": len(composition_intent_rows),
        "intent_counts": dict(composition_intent_counts),
        "by_intent_and_ppo_action": {
            intent: dict(actions) for intent, actions in composition_intent_action_counts.items()
        },
        "decision_status_counts": dict(composition_intent_status_counts),
        "reconciliation_status_counts": dict(Counter(row["reconciliation_status"] for row in composition_intent_rows)),
        "execution_classification_counts": dict(Counter(row["execution_classification"] for row in composition_intent_rows)),
        "delta_counts": dict(Counter(row["observed_unit_change"] for row in composition_intent_rows)),
        "by_intent_reconciliation": {
            intent: dict(Counter(row["reconciliation_status"] for row in composition_intent_rows if row["intent"] == intent))
            for intent in sorted({row["intent"] for row in composition_intent_rows})
        },
        "by_action_reconciliation": {
            action: dict(Counter(row["reconciliation_status"] for row in composition_intent_rows if row["action"] == action))
            for action in sorted({row["action"] for row in composition_intent_rows})
        },
        "correlated_examples": composition_intent_rows[:100],
        "correlation_scope": "exact_engine_player_round_global_sequence_composition_identity",
        "interpretation": "correlation_only_not_causality",
    }

    result = {
        "schema_version": TRACE_SCHEMA_VERSION,
        "match_id": match_id,
        "decision_count": len(records),
        "status_counts": dict(statuses),
        "strategy_metrics": {
            "active_strategy_counts": dict(strategy_counts),
            "transition_counts": dict(strategy_transitions),
            "provenance_counts": dict(strategy_provenance_counts),
            "by_player": {key: dict(value) for key, value in strategy_by_player.items()},
        },
        "composition_plan_metrics": {
            "counts": dict(plan_counts),
            "target_level_status_reasons": dict(target_level_status_reasons),
            "target_level_revisions": dict(plan_revisions),
            "transitions": dict(plan_transitions),
            "by_player": {key: dict(value) for key, value in plan_by_player.items()},
        },
        "recurrent_memory_metrics": {
            "status_counts": dict(memory_counts),
            "reset_reason_counts": dict(memory_reset_reasons),
            "by_player": {key: dict(value) for key, value in memory_by_player.items()},
        },
        "unit_intent_metrics": dict(unit_intent_counts),
        "composition_intent_action_metrics": composition_intent_metrics,
        "evidence_domain_counts": {key: dict(value) for key, value in evidence_counts.items()},
        "by_player": {key: dict(value) for key, value in by_player.items()},
        "by_round": {key: dict(value) for key, value in by_round.items()},
        "by_action": {key: dict(value) for key, value in action_types.items()},
        "records": records,
        "limitations": [
            "Ação/contexto só é matched quando a auditoria de identidade nativa confirma a chave exata.",
            "Snapshots do Evaluator exigem identidade de engine, jogador, round, sequência global e composição/version exatas.",
            "Outcome é vínculo temporal posterior no mesmo jogador e episódio de engine, com horizontes por round/step; não causalidade.",
            "Ausência de evidência é reportada como não observável; não é inferida nem preenchida.",
            "Recomendação do Evaluator é baseline diagnóstico e nunca target/action do PPO.",
        ],
    }
    db.close()
    return result


def format_end_to_end_decision_trace(audit: dict) -> str:
    lines = [
        "# Trilha ponta a ponta por decisão PPO",
        "",
        f"- Decisões na trilha: {audit.get('decision_count', 0)}.",
        "- O Evaluator é referência diagnóstica; não é ação-alvo do PPO.",
        "- Resultados posteriores são correlação temporal, não causalidade.",
        "- Composição e nível-alvo são reportados com sua origem/proveniência nativa. O Viewer distingue identidade de composição (proveniência diagnóstica) das features de validade/membership realmente consumidas pelo encoder semântico.",
        "- Estratégia econômica é a escolha explícita da cabeça estratégica do PPO; a policy de ação é condicionada pela estratégia ativa.",
        "- Postura do Economic Controller/Strategic Planner aparece em namespace de shadow separado e nunca é apresentada como escolha do PPO.",
        "",
        "## Cobertura por status",
        "",
    ]
    for status, count in sorted((audit.get("status_counts") or {}).items()):
        lines.append(f"- {status}: {count}")
    lines.extend(["", "## Cobertura de evidências entregues ao PPO", ""])
    for domain, counts in sorted((audit.get("evidence_domain_counts") or {}).items()):
        lines.append(f"- {domain}: " + ", ".join(f"{name}={count}" for name, count in sorted(counts.items())))
    strategy_metrics = audit.get("strategy_metrics") or {}
    lines.extend(["", "## Estratégia econômica escolhida pelo PPO", ""])
    lines.append(
        f"- Decisões de fronteira: {(strategy_metrics.get('transition_counts') or {}).get('decision_boundaries', 0)}."
    )
    lines.append(
        f"- Trocas efetivas de estratégia: {(strategy_metrics.get('transition_counts') or {}).get('strategy_switches', 0)}."
    )
    lines.append("- Estratégias ativas por decisão:")
    for name, count in sorted((strategy_metrics.get("active_strategy_counts") or {}).items()):
        lines.append(f"  - {name}: {count}")
    for player, counts in sorted((strategy_metrics.get("by_player") or {}).items()):
        lines.append(f"- Jogador {player}: " + ", ".join(f"{name}={count}" for name, count in sorted(counts.items())))

    plan_metrics = audit.get("composition_plan_metrics") or {}
    memory_metrics = audit.get("recurrent_memory_metrics") or {}
    lines.extend(["", "## Continuidade da memória recorrente GRU", ""])
    for status, count in sorted((memory_metrics.get("status_counts") or {}).items()):
        lines.append(f"- {status}: {count}")
    for reason, count in sorted((memory_metrics.get("reset_reason_counts") or {}).items()):
        lines.append(f"- Reset ({reason}): {count}")
    lines.append("- Somente metadados compactos são registrados; tensores hidden completos não são persistidos.")
    lines.extend(["", "## Intenção de unidade observada na ação PPO", ""])
    for name, count in sorted((audit.get("unit_intent_metrics") or {}).items()):
        lines.append(f"- {name}: {count}")
    composition_intent_metrics = audit.get("composition_intent_action_metrics") or {}
    lines.extend(["", "## Intenção da composição × ação PPO (correlação exata)", ""])
    lines.append(f"- Intenções correlacionadas a uma decisão PPO: {composition_intent_metrics.get('intent_observation_count', 0)}.")
    lines.append(f"- Escopo do vínculo: {composition_intent_metrics.get('correlation_scope', 'indisponível')}.")
    lines.append("- Contagens por intenção e ação PPO:")
    for intent, action_counts in sorted((composition_intent_metrics.get("by_intent_and_ppo_action") or {}).items()):
        lines.append(f"  - {intent}: " + ", ".join(f"{action}={count}" for action, count in sorted(action_counts.items())))
    lines.append("- Estado da cobertura:")
    for status_name, count in sorted((composition_intent_metrics.get("decision_status_counts") or {}).items()):
        lines.append(f"  - {status_name}: {count}")
    lines.append("- Reconciliação da execução e dos deltas nativos:")
    for status_name, count in sorted((composition_intent_metrics.get("reconciliation_status_counts") or {}).items()):
        lines.append(f"  - {status_name}: {count}")
    lines.append(
        "- A classificação abaixo descreve a execução do evento de ação correlacionado, "
        "não a realização da intenção de unidade. policy_executed significa apenas que "
        "a ação PPO foi registrada como executada; a realização da intenção depende do delta nativo separado."
    )
    lines.append("- Classificação da execução da ação correlacionada:")
    for status_name, count in sorted((composition_intent_metrics.get("execution_classification_counts") or {}).items()):
        lines.append(f"  - {status_name}: {count}")
    lines.append("- Deltas observados:")
    for status_name, count in sorted((composition_intent_metrics.get("delta_counts") or {}).items()):
        lines.append(f"  - {status_name}: {count}")
    lines.append("- Cobertura por intenção:")
    for intent, counts in sorted((composition_intent_metrics.get("by_intent_reconciliation") or {}).items()):
        lines.append(f"  - {intent}: " + ", ".join(f"{name}={count}" for name, count in sorted(counts.items())))
    lines.append("- Cobertura por ação:")
    for action, counts in sorted((composition_intent_metrics.get("by_action_reconciliation") or {}).items()):
        lines.append(f"  - {action}: " + ", ".join(f"{name}={count}" for name, count in sorted(counts.items())))
    lines.append("- Exemplos correlacionados (limitados a 100; correlação não prova causalidade):")
    for example in composition_intent_metrics.get("correlated_examples", []):
        lines.append(
            f"  - jogador={example.get('player_id')} round={example.get('round')} "
            f"seq={example.get('player_decision_sequence')} unidade={example.get('champion_id')} "
            f"intenção={example.get('intent')} ação={example.get('action')} "
            f"relação={example.get('action_relation')} mudança={example.get('observed_unit_change')} "
            f"reconciliação={example.get('reconciliation_status')} execução={example.get('execution_classification')} "
            f"reward_ação={example.get('action_reward') if example.get('action_reward') is not None else '—'}."
        )
    lines.append("- Vínculos usam identidade exata; ausência de delta identificável não significa compra ignorada ou decisão errada.")
    lines.append("- Intenções do Planner/Evaluator permanecem evidência shadow separada; não são alvo nem entrada da policy.")
    controller_statuses = audit.get("status_counts") or {}
    lines.extend(["", "## Controller shadow (referência separada)", ""])
    lines.append(
        f"- Decisões com diagnóstico do Controller/Planner: {controller_statuses.get('controller_shadow_available', 0)}."
    )
    lines.append("- Os payloads completos permanecem no campo controller_shadow de cada decisão; não são entradas de policy.")

    lines.extend(["", "## Proveniência da cabeça estratégica PPO", ""])
    lines.append("- Classificação por decisão (seleção nova, retenção, reset, máscara inválida, fallback ou inconclusivo):")
    for label, count in sorted((audit.get("strategy_metrics") or {}).get("provenance_counts", {}).items()):
        lines.append(f"  - {label}: {count}")
    lines.append("- A seleção é reconstruível somente quando identidade, input efetivo, máscara, logits pré/pós-máscara e probabilidades estão presentes.")
    lines.append("- Fatores/contexto exibem fonte e validade; não são explicações causais post-hoc. GRU é representada por identidade, contrato e normas, sem duplicar o tensor oculto.")
    lines.extend(["", "## Composição e nível-alvo entregues à policy", ""])
    for name, count in sorted((plan_metrics.get("counts") or {}).items()):
        lines.append(f"- {name}: {count}")
    lines.append("- Status do target-level por motivo:")
    for reason, count in sorted((plan_metrics.get("target_level_status_reasons") or {}).items()):
        lines.append(f"  - {reason}: {count}")
    for reason, count in sorted((plan_metrics.get("target_level_revisions") or {}).items()):
        lines.append(f"- Revisão de nível-alvo ({reason}): {count}")
    for name, count in sorted((plan_metrics.get("transitions") or {}).items()):
        lines.append(f"- Transição de plano ({name}): {count}")
    for player, counts in sorted((plan_metrics.get("by_player") or {}).items()):
        lines.append(f"- Jogador {player}: " + ", ".join(f"{name}={count}" for name, count in sorted(counts.items())))

    lines.extend([
        "",
        "## Trilha de decisões e trade-offs",
        "",
        "| Jogador | Round | Seq. | Ação PPO | Estratégia ativa | Proveniência PPO | Fatores/contexto | Troca | Motivo da fronteira | Composição@versão | Nível-alvo | Gold/Level/XP | Controller shadow | Evaluator × PPO | Reward ação | Opportunity cost | Outcome posterior | Status |",
        "|---:|---:|---:|---|---|---|---|---|---|---|---|---|---|---|---:|---:|---|---|",
    ])
    for record in audit.get("records", ()):
        identity = record.get("identity") or {}
        ppo = record.get("ppo") or {}
        strategy = ppo.get("strategy_decision") or {}
        strategy_provenance = ppo.get("strategy_provenance") or {}
        strategy_context = strategy_provenance.get("strategy_context") or {}
        strategy_factor_label = (
            str(strategy_context.get("source") or "—") + ":"
            + str(strategy_context.get("status") or "unavailable")
            + " " + str(strategy_context.get("feature_names") or [])
        )
        plan = ppo.get("composition_plan") or {}
        composition = plan.get("composition") or {}
        target = plan.get("target_level") or {}
        rewards = ppo.get("reward_components") or {}
        opportunity = ppo.get("opportunity_cost_evidence") or {}
        opportunity_items = opportunity.get("items")
        opportunity_value = None
        if isinstance(opportunity_items, list):
            values = [
                item.get("value") for item in opportunity_items
                if isinstance(item, dict) and isinstance(item.get("value"), (int, float))
            ]
            opportunity_value = sum(values) if values else None
        action_reward = (
            rewards.get("action") if isinstance(rewards, dict)
            else None
        )
        economy = ppo.get("economy_context") or {}
        economy_label = "/".join(
            str(economy.get(name)) if economy.get(name) is not None else "—"
            for name in ("gold", "level", "xp")
        )
        later_outcomes = record.get("outcomes") or []
        later_outcome = (
            later_outcomes[0]
            if isinstance(later_outcomes, list) and later_outcomes
            and isinstance(later_outcomes[0], dict) else {}
        )
        later_state = later_outcome.get("state_after") or {}
        if not isinstance(later_state, dict):
            later_state = {}
        temporal = record.get("temporal_outcomes") or {}
        horizons = temporal.get("horizons") or {}
        horizon_labels = ",".join(
            f"{name}:{(horizons.get(name) or {}).get('status', 'missing')}"
            for name in ("immediate", "next_round", "medium_term", "match_end")
        )
        outcome_label = (
            f"place={later_outcome.get('placement', later_state.get('placement', '—'))}, "
            f"HP={later_state.get('hp', '—')}; horizons={horizon_labels}"
            if later_outcome or temporal else "indisponível"
        )
        status = record.get("status") or {}
        controller = record.get("controller_shadow") or {}
        controller_economic = controller.get("economic_controller_decision") or {}
        controller_decision = controller_economic.get("decision") or {}
        if not isinstance(controller_decision, dict):
            controller_decision = {}
        controller_planner = controller.get("strategic_planner_decision") or {}
        if not isinstance(controller_planner, dict):
            controller_planner = {}
        planner_decision = controller_planner.get("decision") or {}
        if not isinstance(planner_decision, dict):
            planner_decision = {}
        planner_commitment = controller_planner.get("commitment_after_evaluation") or {}
        if not isinstance(planner_commitment, dict):
            planner_commitment = {}
        evaluator = record.get("evaluator") or {}
        evaluator_comparisons = evaluator.get("comparisons") or {}
        evaluator_comparison = (
            f"base={evaluator_comparisons.get('baseline', '—')}, "
            f"context={evaluator_comparisons.get('contextual', '—')}"
        )
        controller_posture = (
            f"econ:{controller_decision.get('posture') or controller_economic.get('status') or '—'}; "
            f"planner:{planner_commitment.get('composition_direction') or planner_decision.get('composition_decision') or controller_planner.get('status') or '—'}"
        )
        lines.append(
            f"| {identity.get('player_id', '—')} | {identity.get('round', '—')} | "
            f"{identity.get('player_decision_sequence', '—')} | "
            f"{ppo.get('proposed_action') or ppo.get('action') or '—'}"
            f"{' → ' + str(ppo.get('executed_action')) if ppo.get('executed_action') and ppo.get('executed_action') != ppo.get('proposed_action') else ''} | "
            f"{strategy.get('active_strategy') or 'indisponível'} | "
            f"{strategy_provenance.get('kind', 'inconclusive')}/{strategy_provenance.get('status', 'inconclusive')} | "
            f"{strategy_factor_label} | "
            f"{'sim' if strategy.get('transition') is True else 'não' if strategy.get('transition') is False else '—'} | "
            f"{strategy.get('boundary_reason') or '—'} | "
            f"{(str(composition.get('identity')) + '@' + str(composition.get('version'))) if composition.get('identity') else 'indisponível'} | "
            f"{(str(target.get('previous')) + '→' + str(target.get('selected'))) if target.get('previous') and target.get('selected') and target.get('previous') != target.get('selected') else target.get('selected') or '—'} | "
            f"{economy_label} | {controller_posture} | {evaluator_comparison} | "
            f"{action_reward if action_reward is not None else '—'} | "
            f"{opportunity_value if opportunity_value is not None else '—'} | "
            f"{outcome_label} | "
            f"{status.get('plan')}/{status.get('strategy')}/{status.get('outcome')} |"
        )
    lines.extend(["", "## Decisões sem correlação exata", ""])
    for index, record in enumerate(audit.get("records", ()), 1):
        status = record.get("status") or {}
        if any(status.get(name) not in ("matched", "temporally_linked") for name in ("action_context", "composition", "outcome")):
            identity = record.get("identity") or {}
            lines.append(
                f"- #{index}: jogador={identity.get('player_id')} round={identity.get('round')} "
                f"seq={identity.get('player_decision_sequence')} status={status}."
            )
    lines.extend(["", "## Limitações", ""])
    lines.extend(f"- {item}" for item in audit.get("limitations", []))
    lines.append("")
    return "\n".join(lines)
