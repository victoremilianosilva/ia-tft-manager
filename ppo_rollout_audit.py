"""Opt-in, update-boundary export of PPO transition/reward provenance.

No records are serialized during action selection or native stepping. The caller
invokes this module once after a rollout is complete and temporal attribution has
been finalized. The default training path never imports or calls this exporter.
"""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping, Sequence
import json
from pathlib import Path
from typing import Any

from hierarchical_rollout_contract import STRATEGY_CHOICES


_EVENT_CORE_FIELDS = {
    "contract_id", "contract_version", "event_id", "engine_instance_id",
    "episode_id", "player_id", "source_player_decision_sequence",
    "outcome_player_decision_sequence", "event_sequence", "action_type",
    "action_family", "requested_action", "normalized_action", "effective_action",
    "mask_permitted", "preflight_accepted", "handler_applied",
    "decision_advanced", "execution_status", "status_reason", "status_detail",
    "gold_before", "gold_after", "gold_delta", "xp_before", "xp_after",
    "level_before", "level_after", "action_cost", "sale_proceeds",
}
_EVENT_PREFIXES = (
    "economic_", "strategic_", "opportunity_cost_", "acquisition_reward_",
    "unit_progression_", "item_assignment_", "board_quality_",
    "action_efficiency_",
)


def _compact_event(event: Any) -> dict[str, Any] | None:
    if not isinstance(event, Mapping):
        return None
    compact = {}
    for key, value in event.items():
        name = str(key)
        reward_contract_evidence = name.endswith((
            "_reward", "_evidence_available", "_contract_id", "_contract_version"
        ))
        scalar_reward_context = (
            name.startswith(_EVENT_PREFIXES)
            and (value is None or isinstance(value, (str, int, float, bool)))
        )
        if name in _EVENT_CORE_FIELDS or reward_contract_evidence or scalar_reward_context:
            compact[name] = value
    return compact


def _temporal_outcomes(action_context: Mapping[str, Any], event_id: str) -> list[dict[str, Any]]:
    events = action_context.get("temporal_events", ())
    if not isinstance(events, Sequence) or isinstance(events, (str, bytes)):
        return []
    result = []
    for event in events:
        if not isinstance(event, Mapping) or event.get("causal_event_id") != event_id:
            continue
        result.append({
            key: value for key, value in event.items()
            if key in {
                "contract_id", "contract_version", "event_id", "event_type",
                "engine_instance_id", "episode_id", "player_id", "scope",
                "global_sequence", "causal_event_id", "delayed",
            } or str(key).endswith(("_reward", "_outcome", "_delta", "_after"))
        })
    return result


def _training_provenance(manifest: Mapping[str, Any] | None) -> dict[str, Any]:
    if not isinstance(manifest, Mapping):
        return {"status": "not_persisted"}
    source = manifest.get("source", {})
    engine = manifest.get("engine", {})
    policy = manifest.get("policy", {})
    return {
        "status": "manifest_bound",
        "manifest_sha256": manifest.get("manifest_sha256"),
        "identity_sha256": manifest.get("identity_sha256"),
        "source_revision": source.get("revision") if isinstance(source, Mapping) else None,
        "engine_artifact_sha256": engine.get("artifact_sha256") if isinstance(engine, Mapping) else None,
        "initial_policy_state_sha256": manifest.get("initial_policy_state_sha256"),
        "seed": manifest.get("seed"),
        "policy_architecture_version": policy.get("architecture_version") if isinstance(policy, Mapping) else None,
        "checkpoint_hash": None,
        "checkpoint_hash_status": "not_computed_per_update_to_avoid_hot_path_cost",
    }


def iter_rollout_transition_records(
    rollout, *, update: int, training_run_manifest: Mapping[str, Any] | None = None
):
    """Yield exact per-agent transitions with their strategy source and rewards."""
    if isinstance(update, bool) or not isinstance(update, int) or update < 0:
        raise ValueError("update must be a non-negative integer")
    provenance = _training_provenance(training_run_manifest)
    for step_index in range(int(rollout.ptr)):
        for env_index in range(int(rollout.num_envs)):
            transition = rollout.get_transition_metadata(step_index, env_index)
            if transition is None:
                continue
            if not isinstance(transition.get("reward_components"), Mapping):
                raise ValueError(
                    "Rollout reward provenance was not captured; enable "
                    "TFT_PPO_ROLLOUT_AUDIT_PATH before training."
                )
            identity = transition["decision_identity"]
            event = transition.get("action_outcome_event")
            action_context = transition["action_context"]
            strategy_source_index = rollout.resolve_strategy_decision_source(
                step_index, env_index
            )
            strategy_source = None
            if strategy_source_index is not None:
                source_step, source_agent = strategy_source_index
                source_transition = rollout.get_transition_metadata(source_step, source_agent)
                strategy_id = int(rollout.strategy_actions[source_step, source_agent].item())
                strategy_source = {
                    "rollout_step": int(source_step),
                    "strategy_id": strategy_id,
                    "strategy_name": (
                        STRATEGY_CHOICES[strategy_id]
                        if 0 <= strategy_id < len(STRATEGY_CHOICES) else None
                    ),
                    "decision_identity": (
                        source_transition.get("decision_identity")
                        if source_transition is not None else None
                    ),
                }
            policy_action = rollout.actions[step_index, env_index].detach().cpu().tolist()
            action_event = _compact_event(event)
            event_id = event.get("event_id") if isinstance(event, Mapping) else None
            native_rewards = transition["reward_components"]
            record = {
                "schema": "tft.ppo.strategy-reward-transition.v1",
                "update": update,
                "policy_update_before_optimization": max(0, update - 1),
                "training_provenance": provenance,
                "rollout_step": step_index,
                "agent_index": env_index,
                "decision_identity": identity,
                "outcome_snapshot_identity": transition["outcome_snapshot_identity"],
                "decision_hash": transition["decision_hash"],
                "next_identity": transition["next_identity"],
                "next_identity_note": "may be an auto-reset observation; use outcome_snapshot_identity for the state that emitted this reward",
                "next_hash": transition["next_hash"],
                "strategy_source": strategy_source,
                "policy_action": policy_action,
                "policy_action_type": int(policy_action[0]) if policy_action else None,
                "action_outcome_event": action_event,
                "action_event_id": event_id,
                "correlation_status": (
                    "exact" if action_event is not None else "action_outcome_missing"
                ),
                "execution": {
                    "handler_applied": event.get("handler_applied") if isinstance(event, Mapping) else None,
                    "execution_status": event.get("execution_status") if isinstance(event, Mapping) else None,
                    "requested_action": event.get("requested_action") if isinstance(event, Mapping) else None,
                    "effective_action": event.get("effective_action") if isinstance(event, Mapping) else None,
                    "policy_action_matches_requested": (
                        list(event.get("requested_action", ())) == policy_action
                        if isinstance(event, Mapping)
                        and isinstance(event.get("requested_action"), Sequence)
                        and not isinstance(event.get("requested_action"), (str, bytes))
                        else None
                    ),
                },
                "reward_components": native_rewards,
                "ppo_reward_after_temporal_attribution": float(
                    rollout.rewards[step_index, env_index].item()
                ),
                "strategy_reward_after_temporal_attribution": float(
                    rollout.strategy_rewards[step_index, env_index].item()
                ),
                "done": bool(rollout.dones[step_index, env_index].item()),
                "trajectory_valid": bool(rollout.trajectory_valid[step_index, env_index].item()),
                "optimization_valid": bool(rollout.optimization_valid[step_index, env_index].item()),
                "causal_temporal_outcomes": (
                    _temporal_outcomes(action_context, event_id)
                    if isinstance(event_id, str) else []
                ),
            }
            yield record


def append_rollout_audit(
    rollout,
    path: str | Path,
    *,
    update: int,
    training_run_manifest: Mapping[str, Any] | None = None,
) -> int:
    """Append one completed rollout to JSONL and a compact per-update Markdown report."""
    target = Path(path).expanduser()
    target.parent.mkdir(parents=True, exist_ok=True)
    records = list(iter_rollout_transition_records(
        rollout, update=update, training_run_manifest=training_run_manifest
    ))
    if not records:
        return 0

    with target.open("a", encoding="utf-8", newline="\n") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
            stream.write("\n")

    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        strategy = (record.get("strategy_source") or {}).get("strategy_name") or "UNATTRIBUTED"
        event = record.get("action_outcome_event") or {}
        action = event.get("action_family") or str(record.get("policy_action_type"))
        grouped[(strategy, action)].append(record)

    report = [
        f"# PPO strategy/reward provenance — update {update}",
        "",
        f"- Transition rows: {len(records)}",
        f"- Training manifest: {(records[0].get('training_provenance') or {}).get('manifest_sha256') or 'unavailable'}",
        f"- Policy update used for this rollout: {records[0].get('policy_update_before_optimization')}",
        "- Per-update checkpoint hashing is intentionally omitted to avoid copying the full model state on the training path.",
        f"- Exact action-event correlations: {sum(row['correlation_status'] == 'exact' for row in records)}",
        f"- Rows without strategy source: {sum(row['strategy_source'] is None for row in records)}",
        "- Native reward components are the exact Engine carriers: total = action + combat + placement.",
        "- PPO reward is reported separately because temporal attribution may adjust it after the native step.",
        "",
        "| Strategy source | Policy action family | Rows | Applied | Mean native total | Mean action | Mean combat | Mean placement |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for (strategy, action), rows in sorted(grouped.items()):
        count = len(rows)
        applied = sum(row["execution"]["handler_applied"] is True for row in rows)
        means = {
            key: sum(float(row["reward_components"][key]) for row in rows) / count
            for key in ("total", "action", "combat", "placement")
        }
        report.append(
            f"| {strategy} | {action} | {count} | {applied} | "
            f"{means['total']:.6f} | {means['action']:.6f} | "
            f"{means['combat']:.6f} | {means['placement']:.6f} |"
        )
    report.extend([
        "",
        "## Interpretation guardrails",
        "",
        "- A strategy source is the exact same-agent, same-episode strategy boundary retained by RolloutBuffer.",
        "- Rows with no source strategy remain UNATTRIBUTED; no nearest-time or cross-episode matching is attempted.",
        "- ActionOutcomeEvent identity is validated against the source decision identity before export.",
        "- Native action/combat/placement components are not split into invented subcomponents. RewardManager terms present in ActionOutcomeEvent are preserved as evidence.",
        "- The Evaluator is not read or used as a label, target, teacher, or reward source.",
        "",
    ])
    report_path = target.with_suffix(".md")
    with report_path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write("\n".join(report))
    return len(records)
