"""Reconcile terminal player results without conflating alive snapshots and terminal state."""
from __future__ import annotations
from typing import Any


def _int_or_none(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    try:
        parsed = int(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return parsed if parsed == value or isinstance(value, str) and str(parsed) == value.strip() else None


def build_session_result_reconciliation(player_metrics: dict[str, Any] | None, *,
                                        session_metadata: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate player-scoped terminal evidence and placement/alive invariants."""
    metrics = player_metrics if isinstance(player_metrics, dict) else {}
    metadata = session_metadata if isinstance(session_metadata, dict) else {}
    players, issues, placements, player_ids_seen = [], [], {}, set()
    for label, raw in sorted(metrics.items(), key=lambda item: str(item[0])):
        item = raw if isinstance(raw, dict) else {}
        identity = item.get("terminal_identity")
        identity = identity if isinstance(identity, dict) else {}
        capture = item.get("terminal_capture")
        capture = capture if isinstance(capture, dict) else {}
        player_id = identity.get("player_id")
        player_id_key = str(player_id) if player_id is not None else None
        if player_id_key is not None:
            if player_id_key in player_ids_seen:
                issues.append({"code": "SESSION_PLAYER_ID_DUPLICATE",
                    "message": f"Identidade player_id duplicada nos logs: {player_id_key}.",
                    "evidence": {"player_id": player_id_key, "player_log": label}})
            player_ids_seen.add(player_id_key)
        alive, eliminated = item.get("terminal_alive"), item.get("terminal_eliminated")
        if not isinstance(alive, bool): alive = None
        if not isinstance(eliminated, bool): eliminated = None
        if alive is True and eliminated is True:
            status = "conflicting"
            issues.append({"code": "SESSION_TERMINAL_STATUS_CONFLICT",
                "message": f"{label}: terminal_alive=true e terminal_eliminated=true são contraditórios.",
                "evidence": {"player_log": label, "alive": alive, "eliminated": eliminated}})
        elif eliminated is True or alive is False: status = "eliminated"
        elif alive is True: status = "alive"
        else: status = "unknown"
        placement = _int_or_none(item.get("terminal_placement"))
        if placement is None: placement = _int_or_none(item.get("final_placement"))
        if placement is not None:
            placements.setdefault(placement, []).append(str(label))
            if not 1 <= placement <= 8:
                issues.append({"code": "SESSION_PLACEMENT_OUT_OF_RANGE",
                    "message": f"{label}: colocação {placement} está fora do intervalo 1–8.",
                    "evidence": {"player_log": label, "placement": placement}})
        players.append({
            "player_log": str(label), "player_id": player_id,
            "engine_instance_id": identity.get("engine_instance_id"),
            "engine_match_id": identity.get("engine_match_id"), "episode_id": identity.get("episode_id"),
            "decision_sequence": identity.get("decision_sequence"),
            "player_decision_sequence": identity.get("player_decision_sequence"),
            "capture": capture, "terminal_status": status, "terminal_alive": alive,
            "terminal_eliminated": eliminated, "terminal_hp": _int_or_none(item.get("terminal_hp")),
            "placement": placement,
        })
    for placement, labels in sorted(placements.items()):
        if len(labels) > 1:
            issues.append({"code": "SESSION_PLACEMENT_DUPLICATE",
                "message": f"Colocação {placement} atribuída a múltiplos jogadores.",
                "evidence": {"placement": placement, "players": labels}})
    alive_ids = metadata.get("alive_player_ids")
    alive_available = isinstance(alive_ids, (list, tuple, set))
    normalized_alive_ids = {str(value) for value in alive_ids} if alive_available else set()
    if alive_available:
        for player in players:
            if player["player_id"] is None or player["terminal_status"] == "unknown": continue
            expected = str(player["player_id"]) in normalized_alive_ids
            observed = player["terminal_status"] == "alive"
            if expected != observed:
                issues.append({"code": "SESSION_ALIVE_PLAYER_ID_MISMATCH",
                    "message": f"{player['player_log']}: status terminal diverge de alive_player_ids da sessão.",
                    "evidence": {"player_id": player["player_id"],
                        "log_terminal_status": player["terminal_status"], "session_alive": expected}})
    explicit_count = sum(p["terminal_status"] != "unknown" for p in players)
    complete = len(players) == 8 and len(placements) == 8 and set(placements) == set(range(1, 9))
    status = "inconsistent" if issues else ("consistent" if players and explicit_count == len(players) and complete else "partial")
    return {
        "schema_version": 1, "status": status, "player_count": len(players),
        "explicit_terminal_status_count": explicit_count, "placement_count": len(placements),
        "placements_complete_1_to_8": complete, "session_alive_player_ids_available": alive_available,
        "session_alive_player_ids": sorted(normalized_alive_ids),
        "terminal_status_counts": {state: sum(p["terminal_status"] == state for p in players)
            for state in ("alive", "eliminated", "unknown", "conflicting")},
        "players": players, "issues": issues,
        "interpretation": ("Cada linha usa o último state_after observado no player log. O estado econômico "
            "continua separado e pode representar o último snapshot ainda vivo. HP zero isolado não "
            "prova eliminação; alive_player_ids só é comparado quando player_id explícito existe."),
    }


def format_session_result_reconciliation(audit: dict[str, Any]) -> str:
    lines = ["# Reconciliação do resultado final da sessão", "",
        f"- Estado: {audit.get('status', 'unknown')}.",
        f"- Player logs: {audit.get('player_count', 0)}.",
        f"- Status terminal explícito: {audit.get('explicit_terminal_status_count', 0)}.",
        f"- Colocações distintas: {audit.get('placement_count', 0)}.",
        f"- Colocações 1–8 completas: {'sim' if audit.get('placements_complete_1_to_8') else 'não'}.",
        f"- alive_player_ids da sessão disponível: {'sim' if audit.get('session_alive_player_ids_available') else 'não'}.",
        "", "## Evidência por jogador", "",
        "| Player log | player_id | Captura | Status terminal | HP terminal | Colocação |",
        "|---|---:|---|---|---:|---:|"]
    for player in audit.get("players", []):
        capture = player.get("capture") or {}
        label = "/".join(str(capture[k]) for k in ("event_type", "sequence_id", "step") if capture.get(k) is not None) or "indisponível"
        values = (player.get("player_log"), player.get("player_id") or "indisponível", label,
            player.get("terminal_status"), player.get("terminal_hp") if player.get("terminal_hp") is not None else "indisponível",
            player.get("placement") if player.get("placement") is not None else "indisponível")
        lines.append("| " + " | ".join(str(v).replace("|", "\\|") for v in values) + " |")
    lines.extend(["", "## Inconsistências", ""])
    if audit.get("issues"):
        for issue in audit["issues"]:
            lines.append(f"- **{issue['code']}** — {issue['message']}")
            lines.append(f"  - Evidência: {issue.get('evidence')}")
    else: lines.append("- Nenhuma inconsistência explícita detectada.")
    lines.extend(["", "## Fronteiras de captura", "", audit.get("interpretation", ""),
        "", "O estado econômico (final_gold, final_level, final_hp) permanece vinculado ao último "
        "snapshot em que o jogador ainda estava vivo. O estado terminal usa o último state_after "
        "observado, inclusive após eliminação; não são a mesma fotografia.", ""])
    return "\n".join(lines)
