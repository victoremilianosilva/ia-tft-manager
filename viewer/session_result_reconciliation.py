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
    normalized_alive_ids: set[int] = set()
    alive_ids_invalid = []
    alive_ids_duplicates = []
    if alive_available:
        for raw_id in alive_ids:
            parsed_id = _int_or_none(raw_id)
            if parsed_id is None:
                alive_ids_invalid.append(raw_id)
                continue
            if parsed_id in normalized_alive_ids:
                alive_ids_duplicates.append(parsed_id)
            normalized_alive_ids.add(parsed_id)
        if alive_ids_invalid:
            issues.append({"code": "SESSION_ALIVE_PLAYER_ID_INVALID",
                "message": "alive_player_ids contém valores sem identidade inteira explícita.",
                "evidence": {"invalid_ids": alive_ids_invalid}})
        if alive_ids_duplicates:
            issues.append({"code": "SESSION_ALIVE_PLAYER_ID_DUPLICATE",
                "message": "alive_player_ids contém IDs duplicados.",
                "evidence": {"duplicate_ids": sorted(set(alive_ids_duplicates))}})

    # Compare only explicit native player IDs. Labels such as "Jogador 1" are
    # presentation names and are never silently converted into engine IDs.
    terminal_alive_ids: set[int] = set()
    terminal_alive_ids_complete = True
    mapped_player_ids: set[int] = set()
    for player in players:
        player_id = _int_or_none(player.get("player_id"))
        if player_id is None:
            terminal_alive_ids_complete = False
            continue
        if player_id in mapped_player_ids:
            terminal_alive_ids_complete = False
            continue
        mapped_player_ids.add(player_id)
        if player["terminal_status"] == "alive":
            terminal_alive_ids.add(player_id)
        elif player["terminal_status"] in {"unknown", "conflicting"}:
            terminal_alive_ids_complete = False
        if alive_available and player["terminal_status"] != "unknown":
            expected = player_id in normalized_alive_ids
            observed = player["terminal_status"] == "alive"
            if expected != observed:
                issues.append({"code": "SESSION_ALIVE_PLAYER_ID_MISMATCH",
                    "message": f"{player['player_log']}: status terminal diverge de alive_player_ids da sessão.",
                    "evidence": {"player_id": player_id,
                        "log_terminal_status": player["terminal_status"], "session_alive": expected}})

    if alive_available and (not terminal_alive_ids_complete or len(mapped_player_ids) != len(players)):
        issues.append({"code": "SESSION_ALIVE_ID_MAPPING_INCOMPLETE",
            "message": "A reconciliação dos vivos não é conclusiva: há player_id ausente, duplicado ou status terminal desconhecido.",
            "evidence": {"player_log_count": len(players), "unique_explicit_player_ids": len(mapped_player_ids),
                "terminal_alive_ids_complete": terminal_alive_ids_complete}})
    if alive_available and terminal_alive_ids_complete and not alive_ids_invalid and not alive_ids_duplicates:
        if normalized_alive_ids != terminal_alive_ids:
            issues.append({"code": "SESSION_ALIVE_COUNT_RECONCILIATION_MISMATCH",
                "message": "O conjunto de jogadores vivos no encerramento da sessão diverge dos últimos estados terminais explicitamente vivos nos player logs.",
                "evidence": {
                    "session_alive_ids": sorted(normalized_alive_ids),
                    "terminal_alive_ids": sorted(terminal_alive_ids),
                    "session_alive_count": len(normalized_alive_ids),
                    "terminal_alive_count": len(terminal_alive_ids),
                    "session_only_ids": sorted(normalized_alive_ids - terminal_alive_ids),
                    "terminal_only_ids": sorted(terminal_alive_ids - normalized_alive_ids),
                    "comparison": "explicit_player_id_set",
                }})
    explicit_count = sum(p["terminal_status"] != "unknown" for p in players)
    placements_complete = (
        len(players) == 8 and len(placements) == 8
        and set(placements) == set(range(1, 9))
    )
    identity_complete = (
        terminal_alive_ids_complete
        and len(mapped_player_ids) == 8
        and len(players) == 8
    )
    complete = placements_complete and identity_complete
    status = (
        "inconsistent" if issues
        else "consistent" if players and explicit_count == len(players) and complete
        else "partial"
    )
    return {
        "schema_version": 2, "status": status, "player_count": len(players),
        "explicit_terminal_status_count": explicit_count, "placement_count": len(placements),
        "placements_complete_1_to_8": complete, "session_alive_player_ids_available": alive_available,
        "session_alive_player_ids": sorted(normalized_alive_ids),
        "terminal_alive_player_ids": sorted(terminal_alive_ids),
        "terminal_alive_player_ids_complete": terminal_alive_ids_complete,
        "alive_player_id_mapping_count": len(mapped_player_ids),
        "alive_player_id_mapping_unique": len(mapped_player_ids) == sum(
            _int_or_none(p.get("player_id")) is not None for p in players),
        "session_alive_count": len(normalized_alive_ids) if alive_available else None,
        "terminal_alive_count": len(terminal_alive_ids) if terminal_alive_ids_complete else None,
        "terminal_status_counts": {state: sum(p["terminal_status"] == state for p in players)
            for state in ("alive", "eliminated", "unknown", "conflicting")},
        "players": players, "issues": issues,
        "interpretation": ("Cada linha usa o último state_after observado no player log; alive_player_ids "
            "e o contador de vivos são comparados por player_id nativo explícito, sem inferir IDs a partir "
            "dos rótulos dos logs. O estado econômico continua separado e pode representar o último snapshot "
            "ainda vivo, enquanto o estado terminal usa o último state_after observado. HP zero isolado não "
            "prova eliminação. Identidades ausentes, inválidas ou duplicadas impedem uma reconciliação completa."),
    }


def format_session_result_reconciliation(audit: dict[str, Any]) -> str:
    lines = ["# Reconciliação do resultado final da sessão", "",
        f"- Estado: {audit.get('status', 'unknown')}.",
        f"- Player logs: {audit.get('player_count', 0)}.",
        f"- Status terminal explícito: {audit.get('explicit_terminal_status_count', 0)}.",
        f"- Colocações distintas: {audit.get('placement_count', 0)}.",
        f"- Colocações 1–8 completas: {'sim' if audit.get('placements_complete_1_to_8') else 'não'}.",
        f"- alive_player_ids da sessão disponível: {'sim' if audit.get('session_alive_player_ids_available') else 'não'}.",
        f"- Vivos declarados pela sessão: {audit.get('session_alive_count') if audit.get('session_alive_count') is not None else 'indisponível'}.",
        f"- Últimos estados terminais explicitamente vivos: {audit.get('terminal_alive_count') if audit.get('terminal_alive_count') is not None else 'incompleto'}.",
        f"- IDs vivos reconciliados: {'sim' if audit.get('terminal_alive_player_ids_complete') and audit.get('alive_player_id_mapping_count') == audit.get('player_count') == 8 and audit.get('session_alive_player_ids_available') and audit.get('session_alive_player_ids') == audit.get('terminal_alive_player_ids') else 'não / evidência insuficiente'}.",
        "", "## Evidência por jogador", "",
        "| Player log | player_id | Captura | Status terminal | HP terminal | Colocação |",
        "|---|---:|---|---|---:|---:|"]
    for player in audit.get("players", []):
        capture = player.get("capture") or {}
        label = "/".join(str(capture[k]) for k in ("event_type", "sequence_id", "step") if capture.get(k) is not None) or "indisponível"
        player_id = player.get("player_id")
        values = (player.get("player_log"), player_id if player_id is not None else "indisponível", label,
            player.get("terminal_status"), player.get("terminal_hp") if player.get("terminal_hp") is not None else "indisponível",
            player.get("placement") if player.get("placement") is not None else "indisponível")
        lines.append("| " + " | ".join(str(v).replace("|", "\\|") for v in values) + " |")
    lines.extend(["", "## Inconsistências", ""])
    if audit.get("issues"):
        for issue in audit["issues"]:
            lines.append(f"- **{issue['code']}** — {issue['message']}")
            lines.append(f"  - Evidência: {issue.get('evidence')}")
    elif audit.get("status") == "partial":
        lines.append("- Nenhuma divergência explícita foi comprovada, mas a cobertura de identidade/terminal é parcial; não declarar reconciliação completa.")
    else:
        lines.append("- Nenhuma inconsistência explícita detectada.")
    lines.extend(["", "## Fronteiras de captura", "", audit.get("interpretation", ""),
        "", "O estado econômico (final_gold, final_level, final_hp) permanece vinculado ao último "
        "snapshot em que o jogador ainda estava vivo. O estado terminal usa o último state_after "
        "observado, inclusive após eliminação; não são a mesma fotografia.", ""])
    return "\n".join(lines)
