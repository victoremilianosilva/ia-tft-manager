"""Offline, fail-closed attribution and descriptive scale diagnostics.

This module does not emit PPO rewards, fit coefficients or approve activation.
It can summarize native reward-audit distributions without requiring a trained
PPO checkpoint; causal valuation and coefficient approval remain separate gates.
"""
from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from typing import Any


CONTRACT_ID = "tft.reward-causal-attribution.v1"
# Horizons are measured in the acting player's decision sequence, not wall time.
# They bound candidate discovery; they are not claims that an effect lasts this long.
FAMILY_POLICIES = {
    "purchase": {"max_decision_gap": 2, "outcomes": ("combat", "placement")},
    "reroll": {"max_decision_gap": 1, "outcomes": ("combat", "placement")},
    "xp_purchase": {"max_decision_gap": 2, "outcomes": ("combat", "placement")},
    "deploy": {"max_decision_gap": 1, "outcomes": ("combat", "placement")},
    "positioning": {"max_decision_gap": 1, "outcomes": ("combat", "placement")},
    "sale": {"max_decision_gap": 1, "outcomes": ("combat", "placement")},
    "item_action": {"max_decision_gap": 2, "outcomes": ("combat", "placement")},
}
_NON_ACTION_FAMILIES = {"pass"}


def _identity(record: Mapping[str, Any]) -> tuple[str, int, int]:
    engine = str(record.get("engine_instance_id", "")).strip()
    episode = record.get("episode_id")
    player = record.get("player_id")
    if not engine or isinstance(episode, bool) or not isinstance(episode, int) or episode < 0:
        raise ValueError("Identidade Engine/episódio inválida.")
    if isinstance(player, bool) or not isinstance(player, int) or not 0 <= player < 8:
        raise ValueError("player_id inválido.")
    return engine, episode, player


def _sequence(record: Mapping[str, Any], key: str) -> int:
    value = record.get(key)
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{key} inválida.")
    return value


def build_attribution_candidates(
    *, action_events: Sequence[Mapping[str, Any]],
    outcome_events: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    """Return exclusive action→outcome candidates; ambiguous cases fail closed.

    Any later non-PASS action by the same player inside the candidate horizon
    invalidates attribution. Outcomes remain owned by their native combat or
    terminal-placement event; this function never duplicates or moves reward.
    """
    if not isinstance(action_events, Sequence) or not isinstance(outcome_events, Sequence):
        raise TypeError("Coleções de eventos são obrigatórias.")
    actions = []
    action_ids = set()
    for event in action_events:
        if not isinstance(event, Mapping):
            raise ValueError("Action event inválido.")
        if event.get("contract_id") != "tft.reward-action-outcome.v1":
            raise ValueError("Contrato de action event não suportado.")
        if event.get("causal_attribution") != "not_established" or event.get("reward_eligible") is not False:
            raise ValueError("Action event já contém decisão de atribuição/reward.")
        family = event.get("action", {}).get("family")
        if family not in FAMILY_POLICIES and family not in _NON_ACTION_FAMILIES:
            raise ValueError(f"Família sem política causal: {family!r}.")
        event_id = str(event.get("event_id", "")).strip()
        if not event_id or event_id in action_ids:
            raise ValueError("Action event_id ausente ou duplicado.")
        action_ids.add(event_id)
        _identity(event)
        source_sequence = _sequence(event.get("source_decision", {}), "player_decision_sequence")
        outcome_sequence = _sequence(event.get("outcome_snapshot", {}), "player_decision_sequence")
        if outcome_sequence <= source_sequence:
            raise ValueError("Outcome snapshot não sucede a decisão de origem.")
        if event.get("action", {}).get("handler_applied") is not True:
            continue
        actions.append(event)

    outcomes = []
    outcome_ids = set()
    for event in outcome_events:
        if not isinstance(event, Mapping):
            raise ValueError("Outcome event inválido.")
        if event.get("source") not in ("native_pvp_resolution", "validated_terminal_placement"):
            raise ValueError("Outcome sem produtor nativo aceito.")
        _identity(event)
        event_id = str(event.get("event_id", "")).strip()
        if not event_id or event_id in outcome_ids:
            raise ValueError("Outcome event_id ausente ou duplicado.")
        outcome_ids.add(event_id)
        if not isinstance(event.get("reward"), (int, float)) or isinstance(event.get("reward"), bool):
            raise ValueError("Outcome reward inválido.")
        if not math.isfinite(float(event["reward"])):
            raise ValueError("Outcome reward não finito.")
        outcomes.append(event)

    results = []
    for outcome in outcomes:
        identity = _identity(outcome)
        outcome_seq = _sequence(outcome, "player_decision_sequence")
        kind = "combat" if outcome["source"] == "native_pvp_resolution" else "placement"
        prior = [
            action for action in actions
            if _identity(action) == identity
            and _sequence(action.get("source_decision", {}), "player_decision_sequence") < outcome_seq
            and action.get("action", {}).get("family") in FAMILY_POLICIES
            and kind in FAMILY_POLICIES[action["action"]["family"]]["outcomes"]
            and 0 < outcome_seq - _sequence(action["source_decision"], "player_decision_sequence")
                <= FAMILY_POLICIES[action["action"]["family"]]["max_decision_gap"]
        ]
        if len(prior) == 1:
            selected = prior[0]
            source_seq = _sequence(selected["source_decision"], "player_decision_sequence")
            intervening = [
                action for action in actions
                if _identity(action) == identity
                and source_seq < _sequence(action["source_decision"], "player_decision_sequence") < outcome_seq
                and action is not selected
                and action["action"]["family"] not in _NON_ACTION_FAMILIES
            ]
        else:
            selected = None
            intervening = []
        if selected is not None and not intervening:
            results.append({
                "contract_id": CONTRACT_ID,
                "outcome_event_id": outcome.get("event_id"),
                "action_event_id": selected.get("event_id"),
                "attribution": "exclusive_candidate",
                "causal_attribution": "candidate_not_proven",
                "decision_gap": outcome_seq - _sequence(selected["source_decision"], "player_decision_sequence"),
                "horizon": FAMILY_POLICIES[selected["action"]["family"]]["max_decision_gap"],
                "reward_moved": False,
                "reward": None,
                "reason": "single_action_without_intervening_non_pass_action",
            })
        else:
            results.append({
                "contract_id": CONTRACT_ID,
                "outcome_event_id": outcome.get("event_id"),
                "action_event_id": None,
                "attribution": "ambiguous" if prior else "unattributed",
                "causal_attribution": "not_established",
                "decision_gap": None,
                "horizon": None,
                "reward_moved": False,
                "reward": None,
                "reason": "multiple_or_intervening_actions" if prior else "no_action_in_family_horizon",
            })
    return results



def extract_native_outcome_events(reward_audit: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Normalize native combat/placement audit records for attribution analysis."""
    if not isinstance(reward_audit, Mapping):
        raise TypeError("Reward audit deve ser um objeto.")
    if reward_audit.get("contract_id") != "tft.ppo.reward-audit.v5" or reward_audit.get("contract_version") != 5:
        raise ValueError("Reward audit contract não suportado.")
    engine = str(reward_audit.get("engine_instance_id", "")).strip()
    episode = reward_audit.get("episode_id")
    rows = reward_audit.get("player_rewards")
    if not engine or isinstance(episode, bool) or not isinstance(episode, int):
        raise ValueError("Identidade do reward audit inválida.")
    if not isinstance(rows, Sequence) or len(rows) != 8:
        raise ValueError("Reward audit deve conter oito jogadores.")
    result = []
    for row in rows:
        if not isinstance(row, Mapping):
            raise ValueError("Player reward audit inválido.")
        player_id = row.get("player_id")
        sequence = row.get("outcome_player_decision_sequence")
        if isinstance(player_id, bool) or not isinstance(player_id, int):
            raise ValueError("player_id inválido no reward audit.")
        if isinstance(sequence, bool) or not isinstance(sequence, int):
            raise ValueError("Sequência de outcome inválida no reward audit.")
        for key in ("combat_outcome", "terminal_placement"):
            outcome = row.get(key)
            if outcome is None:
                continue
            if not isinstance(outcome, Mapping):
                raise ValueError("Outcome nativo inválido no reward audit.")
            result.append({
                "event_id": outcome.get("event_id"),
                "engine_instance_id": engine,
                "episode_id": episode,
                "player_id": player_id,
                "player_decision_sequence": sequence,
                "source": outcome.get("source"),
                "reward": outcome.get("reward"),
                "combat_sequence": outcome.get("combat_sequence"),
                "placement": outcome.get("placement"),
            })
    return result


def validate_calibration_manifest(manifest: Mapping[str, Any]) -> dict[str, Any]:
    """Validate evidence prerequisites; never fit or approve coefficients."""
    if not isinstance(manifest, Mapping):
        raise TypeError("Calibration manifest deve ser um objeto.")
    required = (
        "dataset_hash", "code_revision", "engine_revision", "catalog_hash",
        "train_episode_ids", "validation_episode_ids", "test_episode_ids",
        "seed_manifest_hash", "pre_registered_hypothesis",
        "baseline_report_hash", "candidate_report_hash", "ablation_report_hash",
    )
    missing = [key for key in required if not manifest.get(key)]
    if missing:
        raise ValueError("Calibration sem evidência obrigatória: " + ", ".join(missing))
    splits = [set(manifest[key]) for key in
              ("train_episode_ids", "validation_episode_ids", "test_episode_ids")]
    if any(not split for split in splits):
        raise ValueError("Train/validation/test não podem ser vazios.")
    if splits[0] & splits[1] or splits[0] & splits[2] or splits[1] & splits[2]:
        raise ValueError("Episodes de train/validation/test se sobrepõem.")
    return {
        "contract_id": "tft.reward-calibration-evidence.v1",
        "status": "evidence_complete_pending_statistical_review",
        "coefficients_approved": False,
        "reward_activation_allowed": False,
        "missing": [],
    }



def summarize_native_opportunity_reward_scale(
    reward_audits: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Describe the active native opportunity component using audit records only.

    This is a scale diagnostic, not a coefficient fit or approval. It can be
    populated by deterministic/native self-play and does not require a PPO
    checkpoint or a functioning learned policy.
    """
    if (
        not isinstance(reward_audits, Sequence)
        or isinstance(reward_audits, (str, bytes))
        or not reward_audits
    ):
        raise ValueError("Ao menos um reward audit nativo é obrigatório.")

    opportunity_values: list[float] = []
    reference_magnitudes: list[float] = []
    decision_count = 0
    evidence_count = 0
    episode_ids: set[tuple[str, int]] = set()

    for audit in reward_audits:
        if not isinstance(audit, Mapping):
            raise ValueError("Reward audit inválido.")
        if (
            audit.get("contract_id") != "tft.ppo.reward-audit.v5"
            or audit.get("contract_version") != 5
        ):
            raise ValueError("Reward audit contract v5 é obrigatório para calibração.")
        engine = str(audit.get("engine_instance_id", "")).strip()
        episode = audit.get("episode_id")
        rows = audit.get("player_rewards")
        if (
            not engine or isinstance(episode, bool) or not isinstance(episode, int)
            or episode < 0 or not isinstance(rows, Sequence)
            or isinstance(rows, (str, bytes)) or len(rows) != 8
        ):
            raise ValueError("Reward audit sem identidade ou oito jogadores.")
        episode_ids.add((engine, episode))

        for row in rows:
            if not isinstance(row, Mapping):
                raise ValueError("Player reward audit inválido.")
            decision_count += 1
            opportunity = row.get("opportunity_cost_reward")
            if opportunity is None:
                continue
            if (
                not isinstance(opportunity, Mapping)
                or opportunity.get("contract_id") != "tft.ppo.opportunity-cost-native"
                or opportunity.get("contract_version") != 1
                or not isinstance(opportunity.get("evidence_available"), bool)
            ):
                raise ValueError("Opportunity-cost reward audit contract inválido.")
            if not opportunity["evidence_available"]:
                continue
            value = opportunity.get("total")
            if (
                isinstance(value, bool) or not isinstance(value, (int, float))
                or not math.isfinite(float(value)) or abs(float(value)) > 0.010001
            ):
                raise ValueError("Opportunity-cost reward audit value inválido.")
            opportunity_values.append(float(value))
            evidence_count += 1

            board = row.get("board_quality_shadow")
            if isinstance(board, Mapping):
                candidate = board.get("shadow_reward")
                if isinstance(candidate, (int, float)) and not isinstance(candidate, bool) and math.isfinite(float(candidate)):
                    reference_magnitudes.append(abs(float(candidate)))
            economy = row.get("economic_contextual_reward")
            if isinstance(economy, Mapping):
                candidate = economy.get("total")
                if isinstance(candidate, (int, float)) and not isinstance(candidate, bool) and math.isfinite(float(candidate)):
                    reference_magnitudes.append(abs(float(candidate)))
            strategic = row.get("strategic_coherence_reward")
            if isinstance(strategic, Mapping):
                components = strategic.get("components")
                candidate = components.get("total") if isinstance(components, Mapping) else None
                if isinstance(candidate, (int, float)) and not isinstance(candidate, bool) and math.isfinite(float(candidate)):
                    reference_magnitudes.append(abs(float(candidate)))

    def distribution(values: list[float]) -> dict[str, Any]:
        if not values:
            return {"count": 0, "mean": None, "median": None, "p90": None, "max_abs": None}
        ordered = sorted(values)
        p90 = ordered[max(0, math.ceil(0.90 * len(ordered)) - 1)]
        return {
            "count": len(values),
            "mean": sum(values) / len(values),
            "median": ordered[len(ordered) // 2] if len(ordered) % 2 else
                (ordered[len(ordered) // 2 - 1] + ordered[len(ordered) // 2]) / 2.0,
            "p90": p90,
            "max_abs": max(abs(value) for value in values),
        }

    opportunity_distribution = distribution(opportunity_values)
    reference_distribution = distribution(reference_magnitudes)
    reference_median = reference_distribution["median"]
    opportunity_median_abs = (
        distribution([abs(value) for value in opportunity_values])["median"]
        if opportunity_values else None
    )
    return {
        "contract_id": "tft.opportunity-cost-scale-diagnostics.v1",
        "status": "descriptive_native_audit_only",
        "engine_episode_count": len(episode_ids),
        "decision_count": decision_count,
        "evidence_count": evidence_count,
        "evidence_coverage": evidence_count / decision_count if decision_count else 0.0,
        "opportunity_reward": opportunity_distribution,
        "existing_component_abs_magnitude": reference_distribution,
        "median_abs_opportunity_to_reference_ratio": (
            opportunity_median_abs / reference_median
            if opportunity_median_abs is not None and reference_median is not None
            and reference_median > 0.0 else None
        ),
        "ppo_checkpoint_required": False,
        "coefficients_fitted": False,
        "coefficients_approved": False,
        "reward_activation_decision": "not_performed",
    }


def analyze_counterfactual_valuation_reports(*, reports_by_split):
    """Summarize paired native residual effects by episode, without fitting reward weights.

    This is descriptive marginal-effect evidence under the replay runner's fixed
    continuation policy. It is not a causal proof, coefficient fit, or PPO reward.
    Repeated decisions/branches are clustered to one mean per episode and metric
    so long episodes cannot dominate the estimate.
    """
    if not isinstance(reports_by_split, Mapping):
        raise TypeError("reports_by_split deve ser um objeto.")
    required_splits = ("train", "validation", "test")
    if set(reports_by_split) != set(required_splits):
        raise ValueError("São obrigatórios os splits train, validation e test.")

    eligible_metrics = {
        "owned_copy_equivalent",
        "copies_toward_next_star",
        "final_legal_opportunity_count",
    }
    split_episode_ids = {}
    normalized = {}
    continuation_policies = set()
    for split in required_splits:
        reports = reports_by_split[split]
        if not isinstance(reports, Sequence) or isinstance(reports, (str, bytes)) or not reports:
            raise ValueError(f"Split {split} deve conter relatórios.")
        episodes, source_ids, evidence_ids = set(), set(), set()
        rows = []
        for report in reports:
            if not isinstance(report, Mapping) or report.get("contract_id") != "tft.counterfactual-replay-report":
                raise ValueError("Relatório counterfactual com contrato inválido.")
            if report.get("contract_version") != 1 or report.get("complete") is not True:
                raise ValueError("Somente replay completo e versão suportada pode ser analisado.")
            if report.get("reward_activation_allowed") is not False or report.get("scalar_opportunity_cost") is not None:
                raise ValueError("Relatório não está em modo raw evidence-only.")
            continuation_policy = report.get("continuation_policy", "fixed_all_pass")
            if not isinstance(continuation_policy, str) or not continuation_policy.strip():
                raise ValueError("Continuation policy ausente ou inválida.")
            continuation_policies.add(continuation_policy)
            engine = str(report.get("engine_instance_id", "")).strip()
            episode = report.get("episode_id")
            player = report.get("player_id")
            sequence = report.get("source_player_decision_sequence")
            fingerprint = str(report.get("source_audit_fingerprint", "")).strip()
            horizon = report.get("horizon_decisions")
            if (not engine or not fingerprint or isinstance(episode, bool) or
                    not isinstance(episode, int) or episode < 0 or
                    isinstance(player, bool) or not isinstance(player, int) or not 0 <= player < 8 or
                    isinstance(sequence, bool) or not isinstance(sequence, int) or sequence < 1 or
                    isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1):
                raise ValueError("Identidade/horizonte do relatório inválido.")
            source_key = (engine, episode, player, sequence, fingerprint)
            if source_key in source_ids:
                raise ValueError("Snapshot de origem duplicado no mesmo split.")
            source_ids.add(source_key)
            episodes.add(episode)

            branches = report.get("branches")
            if not isinstance(branches, Sequence) or isinstance(branches, (str, bytes)):
                raise ValueError("Branches do relatório inválidos.")
            observed = [b for b in branches if isinstance(b, Mapping) and b.get("observed") is True]
            alternatives = [b for b in branches if isinstance(b, Mapping) and b.get("observed") is False]
            if len(observed) != 1 or not alternatives:
                raise ValueError("Replay precisa de uma branch observada e ao menos uma alternativa.")
            for branch in branches:
                if (not isinstance(branch, Mapping) or branch.get("status") != "completed" or
                        branch.get("handler_applied") is not True or branch.get("horizon_reached") is not True or
                        branch.get("source_audit_fingerprint") != fingerprint):
                    raise ValueError("Branch incompleta ou sem identidade/horizonte comum.")

            deltas = report.get("evidence_deltas")
            if not isinstance(deltas, Sequence) or isinstance(deltas, (str, bytes)):
                raise ValueError("evidence_deltas inválido.")
            for delta in deltas:
                if not isinstance(delta, Mapping):
                    raise ValueError("Evidence delta inválido.")
                evidence_id = str(delta.get("evidence_id", "")).strip()
                if not evidence_id or evidence_id in evidence_ids:
                    raise ValueError("Evidence ID ausente ou duplicado no split.")
                evidence_ids.add(evidence_id)
                metric = delta.get("metric")
                if delta.get("owner") != "opportunity_cost_residual":
                    if delta.get("eligible_for_opportunity_cost") is True:
                        raise ValueError("Evidence de outro reward não pode ser elegível.")
                    continue
                if delta.get("eligible_for_opportunity_cost") is not True:
                    continue
                if metric not in eligible_metrics or delta.get("valuation_status") != "unvalued_raw_delta_only":
                    raise ValueError("Métrica residual não suportada ou já valorada.")
                value = delta.get("alternative_minus_observed")
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                    raise ValueError("Marginal effect residual não finito.")
                rows.append((episode, metric, float(value)))
        if not episodes:
            raise ValueError(f"Split {split} sem episódios.")
        split_episode_ids[split] = episodes
        normalized[split] = rows

    if (split_episode_ids["train"] & split_episode_ids["validation"] or
            split_episode_ids["train"] & split_episode_ids["test"] or
            split_episode_ids["validation"] & split_episode_ids["test"]):
        raise ValueError("Episodes de train/validation/test se sobrepõem.")
    if len(continuation_policies) != 1:
        raise ValueError("Todos os relatórios devem compartilhar a mesma continuation policy.")

    summaries = {}
    for split in required_splits:
        by_metric_episode = {}
        for episode, metric, value in normalized[split]:
            by_metric_episode.setdefault((metric, episode), []).append(value)
        metric_summaries = {}
        for metric in sorted(eligible_metrics):
            episode_values = [
                math.fsum(values) / len(values)
                for (candidate_metric, _episode), values in by_metric_episode.items()
                if candidate_metric == metric
            ]
            n = len(episode_values)
            mean = math.fsum(episode_values) / n if n else None
            if n >= 2:
                variance = math.fsum((value - mean) ** 2 for value in episode_values) / (n - 1)
                standard_deviation = math.sqrt(variance)
                margin = 1.96 * standard_deviation / math.sqrt(n)
                interval = [mean - margin, mean + margin]
            else:
                standard_deviation, interval = None, None
            metric_summaries[metric] = {
                "episode_count": n,
                "comparison_count": sum(
                    len(values) for (candidate_metric, _episode), values in by_metric_episode.items()
                    if candidate_metric == metric
                ),
                "mean_episode_effect": mean,
                "sample_standard_deviation": standard_deviation,
                "approx_95_percent_interval": interval,
                "status": "descriptive_only" if n >= 2 else "insufficient_independent_episodes",
            }
        summaries[split] = metric_summaries

    return {
        "contract_id": "tft.counterfactual-marginal-effects.v1",
        "status": "descriptive_marginal_effects_pending_independent_review",
        "valuation_method": "episode_clustered_paired_branch_delta",
        "continuation_policy": next(iter(continuation_policies)),
        "coefficients_fitted": False,
        "coefficients_approved": False,
        "reward_activation_allowed": False,
        "scalar_opportunity_cost": None,
        "episode_counts": {split: len(ids) for split, ids in split_episode_ids.items()},
        "splits": summaries,
        "limitations": [
            "Effects are conditional on the replay runner's fixed continuation policy.",
            "Episode-clustered descriptive intervals are not a substitute for preregistered causal review.",
            "Economic, board-quality and survival evidence remains owned by existing reward components.",
            "No scalar value or PPO reward is produced.",
        ],
    }

def analyze_action_lifecycles(*, action_events, outcome_events=(), pivot_lookahead=3):
    """Audit delayed outcomes, purchase reversals and pivot evidence without reward shaping."""
    if isinstance(pivot_lookahead, bool) or not isinstance(pivot_lookahead, int) or pivot_lookahead < 1:
        raise ValueError("pivot_lookahead inválido.")
    if not isinstance(action_events, Sequence) or not isinstance(outcome_events, Sequence):
        raise TypeError("Coleções de eventos são obrigatórias.")
    actions, action_ids = [], set()
    for event in action_events:
        if not isinstance(event, Mapping) or event.get("contract_id") != "tft.reward-action-outcome.v1":
            raise ValueError("Action event inválido para lifecycle audit.")
        event_id = str(event.get("event_id", "")).strip()
        if not event_id or event_id in action_ids:
            raise ValueError("Action event_id ausente ou duplicado.")
        action_ids.add(event_id)
        identity = _identity(event)
        family = event.get("action", {}).get("family")
        if family not in FAMILY_POLICIES and family not in _NON_ACTION_FAMILIES:
            raise ValueError(f"Família sem política causal: {family!r}.")
        source_seq = _sequence(event.get("source_decision", {}), "player_decision_sequence")
        outcome_seq = _sequence(event.get("outcome_snapshot", {}), "player_decision_sequence")
        if outcome_seq <= source_seq:
            raise ValueError("Outcome snapshot não sucede a decisão de origem.")
        if event.get("causal_attribution") != "not_established" or event.get("reward_eligible") is not False:
            raise ValueError("Lifecycle audit aceita somente eventos neutros.")
        actions.append((identity, source_seq, event))
    actions.sort(key=lambda row: (row[0], row[1]))
    if len({(identity, seq) for identity, seq, _ in actions}) != len(actions):
        raise ValueError("Mais de um action event para a mesma decisão/jogador.")
    outcomes, outcome_ids = [], set()
    for event in outcome_events:
        if not isinstance(event, Mapping) or event.get("source") not in ("native_pvp_resolution", "validated_terminal_placement"):
            raise ValueError("Outcome sem produtor nativo aceito.")
        identity = _identity(event)
        event_id = str(event.get("event_id", "")).strip()
        if not event_id or event_id in outcome_ids:
            raise ValueError("Outcome event_id ausente ou duplicado.")
        outcome_ids.add(event_id)
        seq = _sequence(event, "player_decision_sequence")
        reward = event.get("reward")
        if isinstance(reward, bool) or not isinstance(reward, (int, float)) or not math.isfinite(float(reward)):
            raise ValueError("Outcome reward inválido.")
        outcomes.append((identity, seq, event))
    acquisitions, reversals, pivots, delayed = {}, [], [], []
    for identity, seq, event in actions:
        family, facts = event["action"]["family"], event.get("facts", {})
        if not isinstance(facts, Mapping):
            raise ValueError("Facts inválidos no action event.")
        if family == "purchase" and event["action"].get("handler_applied") is True:
            for unit in facts.get("units_added", []) or []:
                if not isinstance(unit, Mapping) or not str(unit.get("uuid", "")).strip():
                    raise ValueError("Aquisição sem UUID físico.")
                uuid = str(unit["uuid"])
                acquisition_key = (identity, uuid)
                if acquisition_key in acquisitions:
                    raise ValueError("UUID físico adquirido mais de uma vez sem transição explícita.")
                acquisitions[acquisition_key] = {"identity": identity, "sequence": seq, "event_id": event["event_id"],
                    "champion_id": str(unit.get("champion_id", ""))}
        if family == "sale" and event["action"].get("handler_applied") is True:
            removed, sold_champions = facts.get("units_removed", []) or [], set()
            for unit in removed:
                if not isinstance(unit, Mapping):
                    raise ValueError("Unidade removida inválida.")
                champion = str(unit.get("champion_id", ""))
                if champion:
                    sold_champions.add(champion)
                acquired = acquisitions.get((identity, str(unit.get("uuid", ""))))
                if acquired and acquired["identity"] == identity and seq > acquired["sequence"]:
                    reversals.append({"contract_id": "tft.reward-action-lifecycle.v1", "kind": "purchase_reversed_by_sale",
                        "source_action_event_id": acquired["event_id"], "reversal_action_event_id": event["event_id"],
                        "unit_uuid": str(unit["uuid"]), "champion_id": acquired["champion_id"],
                        "decision_gap": seq-acquired["sequence"], "causal_attribution": "not_established", "reward": None})
            if sold_champions:
                for candidate_identity, candidate_seq, candidate in actions:
                    if candidate_identity != identity or not seq < candidate_seq <= seq + pivot_lookahead:
                        continue
                    if candidate["action"]["family"] != "purchase" or candidate["action"].get("handler_applied") is not True:
                        continue
                    added_champions = sorted({str(unit.get("champion_id", "")) for unit in
                        (candidate.get("facts", {}).get("units_added", []) or [])
                        if isinstance(unit, Mapping) and str(unit.get("champion_id", ""))})
                    changed = [champion for champion in added_champions if champion and champion not in sold_champions]
                    if changed:
                        pivots.append({"contract_id": "tft.reward-action-lifecycle.v1", "kind": "pivot_candidate",
                            "sale_event_id": event["event_id"], "later_purchase_event_id": candidate["event_id"],
                            "sold_champions": sorted(sold_champions), "new_champions": changed,
                            "decision_gap": candidate_seq-seq, "causal_attribution": "not_established", "reward": None})
                        break
    for identity, seq, event in actions:
        family = event["action"]["family"]
        if family not in FAMILY_POLICIES:
            continue
        for outcome_identity, outcome_seq, outcome in outcomes:
            gap = outcome_seq-seq
            if outcome_identity == identity and 0 < gap <= FAMILY_POLICIES[family]["max_decision_gap"]:
                delayed.append({"contract_id": "tft.reward-action-lifecycle.v1", "action_event_id": event["event_id"],
                    "outcome_event_id": outcome["event_id"], "action_family": family, "decision_gap": gap,
                    "horizon": FAMILY_POLICIES[family]["max_decision_gap"], "status": "temporal_candidate_only",
                    "causal_attribution": "not_established", "reward": None, "reward_moved": False})
    return {"contract_id": "tft.reward-action-lifecycle.v1", "status": "audit_only",
        "delayed_outcome_candidates": delayed, "reversals": reversals, "pivot_candidates": pivots,
        "reward_moved": False, "reward": None}


def audit_reward_hacking_patterns(action_events):
    """Flag adversarial action loops for tests/review; never creates a score or penalty."""
    if not isinstance(action_events, Sequence):
        raise TypeError("Action events devem ser uma sequência.")
    rows, seen = [], set()
    for event in action_events:
        if not isinstance(event, Mapping) or event.get("contract_id") != "tft.reward-action-outcome.v1":
            raise ValueError("Action event inválido para reward-hacking audit.")
        event_id = str(event.get("event_id", "")).strip()
        if not event_id or event_id in seen:
            raise ValueError("Action event_id ausente ou duplicado.")
        seen.add(event_id)
        if event.get("action", {}).get("handler_applied") is not True:
            continue
        identity = _identity(event)
        seq = _sequence(event.get("source_decision", {}), "player_decision_sequence")
        family = event.get("action", {}).get("family")
        if family not in FAMILY_POLICIES and family not in _NON_ACTION_FAMILIES:
            raise ValueError(f"Família sem política causal: {family!r}.")
        rows.append((identity, seq, family, event))
    rows.sort(key=lambda row: (row[0], row[1]))
    findings = []
    for identity, seq, family, event in rows:
        window = [row for row in rows if row[0] == identity and seq-3 <= row[1] <= seq]
        pattern = None
        if family == "reroll" and sum(row[2] == "reroll" for row in window) >= 3:
            pattern = "repeated_reroll_farming_candidate"
        elif family == "positioning" and sum(row[2] == "positioning" for row in window) >= 3:
            pattern = "repeated_positioning_farming_candidate"
        elif family == "pass" and sum(row[2] == "pass" for row in window) >= 4:
            pattern = "pass_streak_candidate"
        elif family == "sale":
            sold_uuids = {str(unit.get("uuid", "")) for unit in
                (event.get("facts", {}).get("units_removed", []) or []) if isinstance(unit, Mapping)}
            churned = any(
                row[2] == "purchase" and
                bool(sold_uuids & {str(unit.get("uuid", "")) for unit in
                    (row[3].get("facts", {}).get("units_added", []) or []) if isinstance(unit, Mapping)})
                for row in window if row[1] < seq
            )
            if churned:
                pattern = "purchase_sale_churn_candidate"
        if pattern:
            findings.append({"contract_id": "tft.reward-hacking-audit.v1", "pattern": pattern,
                "engine_instance_id": identity[0], "episode_id": identity[1], "player_id": identity[2],
                "through_decision_sequence": seq, "trigger_event_id": event["event_id"],
                "status": "synthetic_pattern_detected_not_reward", "reward": None, "reward_moved": False})
    return findings
