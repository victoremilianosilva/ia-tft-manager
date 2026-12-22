"""Same-snapshot, diagnostic-only comparison of PPO movement and native placement proposal."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any


_ACTION_NAMES = {
    0: "BUY",
    1: "REROLL",
    2: "BUY_XP",
    3: "MOVE_BENCH",
    4: "MOVE_BOARD",
    5: "SELL",
    6: "PASS",
    7: "EQUIP_FROM_INVENTORY",
    8: "CRAFT_AND_EQUIP",
}


def _integer(value: Any) -> int | None:
    return value if type(value) is int else None


def compare_ppo_positioning_action(
    action: Any,
    policy_identity: Mapping[str, Any],
    shadow_snapshot: Mapping[str, Any] | None,
) -> dict[str, Any]:
    """Compare a sampled PPO move with the proposal from the exact native decision.

    The result is diagnostic only. Missing/stale identity or proposal evidence is
    reported as inconclusive; an evaluator proposal is never returned to policy.
    """
    result: dict[str, Any] = {
        "contract_id": "tft.viewer.ppo-positioning-comparison.v1",
        "comparison_available": False,
        "status": "inconclusive",
        "reason": "missing_shadow_snapshot",
        "policy_action_is_not_ground_truth": True,
        "recommendation_passed_to_policy": False,
    }
    if not isinstance(shadow_snapshot, Mapping):
        return result
    if shadow_snapshot.get("stale") is True:
        result["reason"] = str(shadow_snapshot.get("stale_reason") or "shadow_snapshot_stale")
        return result

    evaluator = shadow_snapshot.get("action_evaluator_comparison")
    proposal = evaluator.get("strategic_positioning") if isinstance(evaluator, Mapping) else None
    if not isinstance(proposal, Mapping):
        result["reason"] = "native_positioning_proposal_missing"
        return result
    if proposal.get("status") != "positioning_proposal_available":
        result["reason"] = str(proposal.get("reason") or proposal.get("status") or "positioning_proposal_unavailable")
        return result

    identity = proposal.get("identity")
    if not isinstance(identity, Mapping):
        result["reason"] = "proposal_identity_missing"
        return result

    expected = {
        "match_id": _integer(policy_identity.get("engine_match_id")),
        "player_id": _integer(policy_identity.get("player_id")),
        "round": _integer(policy_identity.get("round")),
        "sequence": _integer(policy_identity.get("strategic_context_sequence")),
        "lineup_sequence": _integer(policy_identity.get("strategic_context_sequence")),
        "composition_id": policy_identity.get("composition_id"),
        "composition_version": _integer(policy_identity.get("composition_version")),
    }
    if any(value is None for value in expected.values()) or not expected["composition_id"]:
        result["reason"] = "policy_snapshot_identity_incomplete"
        return result
    for key, value in expected.items():
        if identity.get(key) != value:
            result["reason"] = f"same_snapshot_identity_mismatch:{key}"
            result["expected_identity"] = expected
            result["proposal_identity"] = dict(identity)
            return result

    if hasattr(action, "tolist"):
        action = action.tolist()
    if not isinstance(action, Sequence) or isinstance(action, (str, bytes)) or len(action) < 6:
        result["reason"] = "ppo_action_shape_invalid"
        return result
    values = [_integer(value) for value in action[:6]]
    if any(value is None for value in values):
        result["reason"] = "ppo_action_components_invalid"
        return result

    action_type = values[0]
    policy_move = None
    if action_type == 3:
        policy_move = {"source_zone": "bench", "source_slot": values[2], "target_board_slot": values[3]}
    elif action_type == 4:
        policy_move = {"source_zone": "board", "source_slot": values[4], "target_board_slot": values[5]}

    source = proposal.get("source") if isinstance(proposal.get("source"), Mapping) else {}
    target = proposal.get("target") if isinstance(proposal.get("target"), Mapping) else {}
    evaluator_move = {
        "source_zone": source.get("zone"),
        "source_slot": _integer(source.get("slot")),
        "target_board_slot": _integer(target.get("slot")),
        "champion_id": _integer((proposal.get("unit") or {}).get("champion_id"))
            if isinstance(proposal.get("unit"), Mapping) else None,
        "source_unit_uuid": source.get("unit_uuid"),
        "positioning_evidence": proposal.get("positioning_evidence"),
    }
    result.update({
        "comparison_available": True,
        "status": "divergence",
        "reason": "ppo_action_does_not_match_native_positioning_proposal",
        "identity": expected,
        "policy_action": {
            "type": action_type,
            "name": _ACTION_NAMES.get(action_type, f"UNKNOWN_{action_type}"),
            "move": policy_move,
        },
        "evaluator_proposal": evaluator_move,
    })
    if policy_move is not None and all(
        policy_move[key] == evaluator_move[key]
        for key in ("source_zone", "source_slot", "target_board_slot")
    ):
        result["status"] = "match"
        result["reason"] = "ppo_move_matches_native_positioning_proposal"
    return result
