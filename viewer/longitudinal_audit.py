"""Longitudinal, compatibility-aware learning audit for Viewer session exports.

The module is deliberately read-only: it aggregates completed match summaries and
never feeds evaluator recommendations into PPO or mutates training artifacts.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
from statistics import mean, stdev
from typing import Any, Iterable

SCHEMA_VERSION = 1
SUMMARY_FILENAMES = (
    "longitudinal_session_summary.json",
    "behavioral_report.json",
    "audit_behavioral_report.json",
)
METRIC_FIELDS = (
    "placement", "survival_round", "board_strength", "ending_gold", "purchases",
    "pair_count", "reward_total", "evaluator_match_rate", "ending_hp",
    "economy_gold_mean", "economy_spend_mean", "economy_level_mean",
    "economy_reroll_mean", "composition_changes", "strategy_entropy",
    "action_entropy", "context_adaptation_score", "strategy_stability",
)


def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) else None


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _hash(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


def compatibility_identity(manifest: dict) -> dict:
    """Fields that must match before runs can be pooled as equivalent experiments."""
    contracts = _mapping(manifest.get("contracts"))
    policy = _mapping(manifest.get("policy"))
    config = _mapping(manifest.get("training_config"))
    catalogs = manifest.get("catalogs") if isinstance(manifest.get("catalogs"), list) else []
    source = _mapping(manifest.get("source"))
    engine = _mapping(manifest.get("engine"))
    config = {
        key: value for key, value in config.items()
        if key not in {"seed", "checkpoint_path", "total_updates", "run_name", "output_dir"}
    }
    identity = {
        "algorithm": manifest.get("algorithm"),
        "policy_architecture": policy.get("architecture_id"),
        "policy_version": policy.get("architecture_version"),
        "action_dimensions": policy.get("action_dimensions"),
        "semantic_contract": _mapping(contracts.get("semantic_state")).get("contract"),
        "reward_contract": _mapping(contracts.get("reward")).get("contract_id"),
        "action_mask_contract": _mapping(contracts.get("action_mask")).get("mask_contract"),
        "engine_module": engine.get("module"),
        "catalogs": sorted(
            ({"catalog_id": item.get("catalog_id"), "sha256": item.get("sha256")}
             for item in catalogs if isinstance(item, dict)),
            key=lambda item: str(item.get("catalog_id")),
        ),
        "runtime_features": manifest.get("runtime_features"),
        "training_config": config,
    }
    missing = [key for key in ("algorithm", "policy_architecture", "semantic_contract",
                               "reward_contract", "engine_module", "training_config")
               if identity.get(key) in (None, {}, "")]
    return {"identity": identity, "fingerprint": _hash(identity), "missing_fields": missing,
            "source_revision": source.get("revision"), "seed": manifest.get("seed")}


def _distribution_from_counts(counts: Counter) -> dict:
    counts = Counter({str(key): int(value) for key, value in counts.items()
                      if key not in (None, "") and int(value) > 0})
    total = sum(counts.values())
    entropy = -sum((count / total) * math.log(count / total, 2)
                   for count in counts.values()) if total else None
    return {
        "count": total,
        "counts": dict(sorted(counts.items())),
        "entropy_bits": round(entropy, 6) if entropy is not None else None,
        "normalized_entropy": round(entropy / math.log(max(len(counts), 2), 2), 6)
        if total and len(counts) > 1 else (0.0 if total else None),
    }


def _distribution(values: Iterable[str]) -> dict:
    return _distribution_from_counts(Counter(str(value) for value in values if value not in (None, "")))


def _mean_interval(values: list[float]) -> dict:
    n = len(values)
    if not n:
        return {"n": 0, "mean": None, "stddev": None, "ci95_low": None, "ci95_high": None}
    avg = mean(values)
    sd = stdev(values) if n > 1 else None
    margin = 1.96 * sd / math.sqrt(n) if sd is not None else None
    return {
        "n": n, "mean": round(avg, 6),
        "stddev": round(sd, 6) if sd is not None else None,
        "ci95_low": round(avg - margin, 6) if margin is not None else None,
        "ci95_high": round(avg + margin, 6) if margin is not None else None,
    }


def _wilson(successes: int, n: int) -> dict:
    if not n:
        return {"n": 0, "rate": None, "ci95_low": None, "ci95_high": None}
    z = 1.96
    p = successes / n
    denominator = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denominator
    radius = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denominator
    return {"n": n, "rate": round(p, 6),
            "ci95_low": round(max(0.0, center - radius), 6),
            "ci95_high": round(min(1.0, center + radius), 6)}


def _extract_summary(payload: dict, manifest: dict, run_dir: Path, source_path: Path) -> dict:
    metadata = _mapping(payload.get("session_metadata"))
    explicit = _mapping(payload.get("longitudinal_metrics"))
    outcomes = payload.get("round_outcome_timeline")
    outcomes = outcomes if isinstance(outcomes, list) else []
    decisions = payload.get("decision_timeline")
    decisions = decisions if isinstance(decisions, list) else []
    valid_decisions = [item for item in decisions if isinstance(item, dict)]
    player_outcomes = [item for item in outcomes if isinstance(item, dict)]
    placements = [_number(item.get("placement")) for item in player_outcomes]
    placements = [value for value in placements if value is not None]
    hp_values = [_number(item.get("hp")) for item in player_outcomes]
    hp_values = [value for value in hp_values if value is not None]
    strength = [_number(item.get("board_strength")) for item in player_outcomes]
    strength = [value for value in strength if value is not None]
    rewards = [_number(item.get("reward")) for item in valid_decisions]
    rewards = [value for value in rewards if value is not None]
    actions = [str(item.get("action_name") or item.get("action") or "UNKNOWN")
               for item in valid_decisions]
    strategies = [str(item.get("strategy") or "UNKNOWN") for item in valid_decisions]
    contexts = [str(item.get("context") or item.get("strategic_context") or "UNKNOWN")
                for item in valid_decisions]
    economy = [item for item in outcomes if any(key in item for key in ("gold", "economy_gold", "spend", "xp", "level", "rerolls"))]
    def timeline_mean(*keys):
        values = [_number(next((item.get(key) for key in keys if key in item), None)) for item in economy]
        values = [value for value in values if value is not None]
        return mean(values) if values else None
    composition_values = [str(item.get("composition") or item.get("composition_id") or "") for item in player_outcomes]
    composition_values = [value for value in composition_values if value]
    composition_changes = sum(left != right for left, right in zip(composition_values, composition_values[1:]))
    strategy_dist, action_dist, context_dist = _distribution(strategies), _distribution(actions), _distribution(contexts)
    evaluator = _mapping(payload.get("action_evaluator_decision_metrics"))
    matched = _number(evaluator.get("matched_action_count"))
    ppo_count = _number(evaluator.get("ppo_action_count"))
    evaluator_rate = matched / ppo_count if matched is not None and ppo_count else None

    def explicit_or(name: str, fallback: Any) -> float | None:
        return _number(explicit.get(name)) if name in explicit else _number(fallback)

    return {
        "schema_version": SCHEMA_VERSION,
        "session_id": str(metadata.get("match_id") or payload.get("session_id")
                          or source_path.parent.name),
        "run_id": str(payload.get("run_id") or run_dir.name),
        "checkpoint_id": str(payload.get("checkpoint_id")
                              or _mapping(payload.get("checkpoint")).get("sha256")
                              or _mapping(manifest.get("artifact_manifest")).get("checkpoint_sha256")
                              or "unknown"),
        "seed": manifest.get("seed"),
        "created_at": str(metadata.get("created_at") or payload.get("created_at") or ""),
        "termination_status": str(metadata.get("termination_status") or "unknown"),
        "metrics": {
            "placement": explicit_or("placement", mean(placements) if placements else None),
            "survival_round": explicit_or("survival_round", metadata.get("last_round_index")),
            "board_strength": explicit_or("board_strength", mean(strength) if strength else None),
            "ending_gold": explicit_or("ending_gold", metadata.get("ending_gold")),
            "purchases": explicit_or("purchases", sum(1 for action in actions if action in {"BUY", "BUY_UNIT"})),
            "pair_count": explicit_or("pair_count", metadata.get("pair_count")),
            "reward_total": explicit_or("reward_total", sum(rewards) if rewards else None),
            "evaluator_match_rate": explicit_or("evaluator_match_rate", evaluator_rate),
            "ending_hp": explicit_or("ending_hp", mean(hp_values) if hp_values else None),
            "economy_gold_mean": explicit_or("economy_gold_mean", timeline_mean("gold", "economy_gold")),
            "economy_spend_mean": explicit_or("economy_spend_mean", timeline_mean("spend", "gold_spent")),
            "economy_level_mean": explicit_or("economy_level_mean", timeline_mean("level", "player_level")),
            "economy_reroll_mean": explicit_or("economy_reroll_mean", timeline_mean("rerolls", "reroll_count")),
            "composition_changes": explicit_or("composition_changes", composition_changes if composition_values else None),
            "strategy_entropy": strategy_dist.get("normalized_entropy"),
            "action_entropy": action_dist.get("normalized_entropy"),
            "context_adaptation_score": explicit_or("context_adaptation_score", _context_adaptation(valid_decisions)),
            "strategy_stability": explicit_or("strategy_stability", _strategy_stability(strategies)),
        },
        "decision_quality": {
            "decision_count": len(valid_decisions),
            "action_distribution": _distribution(actions),
            "strategy_distribution": _distribution(strategies),
            "context_distribution": context_dist,
            "context_action_profiles": _context_profiles(valid_decisions),
            "context_strategy_profiles": _context_strategy_profiles(valid_decisions),
            "strategy_stability": _strategy_stability(strategies),
            "action_stability": _strategy_stability(actions),
            "composition_distribution": _distribution(composition_values),
            "strategy_transitions": sum(
                1 for left, right in zip(strategies, strategies[1:]) if left != right
            ),
            "evaluator_matched": int(matched) if matched is not None else None,
            "evaluator_eligible": int(ppo_count) if ppo_count is not None else None,
        },
        "compatibility": compatibility_identity(manifest),
        "source": str(source_path),
    }


def load_sessions(root: str | Path) -> tuple[list[dict], list[dict]]:
    """Load summaries under run directories; malformed inputs become diagnostics."""
    root = Path(root)
    sessions: list[dict] = []
    diagnostics: list[dict] = []
    for manifest_path in sorted(root.rglob("run_manifest.json")):
        run_dir = manifest_path.parent
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if not isinstance(manifest, dict):
                raise ValueError("run_manifest.json must contain an object")
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
            diagnostics.append({"path": str(manifest_path), "status": "invalid_manifest",
                                "reason": str(exc)})
            continue
        summary_paths = [run_dir / name for name in SUMMARY_FILENAMES]
        found = [path for path in summary_paths if path.is_file()]
        if not found:
            diagnostics.append({"path": str(run_dir), "status": "missing_summary",
                                "reason": "No supported behavioral/session summary found"})
            continue
        for summary_path in found:
            try:
                payload = json.loads(summary_path.read_text(encoding="utf-8"))
                if not isinstance(payload, dict):
                    raise ValueError("summary must contain an object")
                sessions.append(_extract_summary(payload, manifest, run_dir, summary_path))
            except (OSError, UnicodeError, json.JSONDecodeError, ValueError, TypeError) as exc:
                diagnostics.append({"path": str(summary_path), "status": "invalid_summary",
                                    "reason": str(exc)})
    return sessions, diagnostics


def _strategy_stability(values: list[str]) -> float | None:
    if len(values) < 2:
        return None
    return round(1.0 - sum(a != b for a, b in zip(values, values[1:])) / (len(values) - 1), 6)


def _context_profiles(decisions: list[dict]) -> dict:
    profiles = defaultdict(Counter)
    for item in decisions:
        context = str(item.get("context") or item.get("strategic_context") or "UNKNOWN")
        action = str(item.get("action_name") or item.get("action") or "UNKNOWN")
        profiles[context][action] += 1
    return {context: _distribution_from_counts(counts) for context, counts in sorted(profiles.items())}


def _context_strategy_profiles(decisions: list[dict]) -> dict:
    profiles = defaultdict(Counter)
    for item in decisions:
        context = str(item.get("context") or item.get("strategic_context") or "UNKNOWN")
        strategy = str(item.get("strategy") or "UNKNOWN")
        profiles[context][strategy] += 1
    return {context: _distribution_from_counts(counts) for context, counts in sorted(profiles.items())}


def _context_adaptation(decisions: list[dict]) -> float | None:
    profiles = _context_profiles(decisions)
    usable = [profile for context, profile in profiles.items() if context != "UNKNOWN" and profile.get("count", 0) >= 2]
    if len(usable) < 2:
        return None
    # Mean pairwise total-variation distance between action distributions by context.
    distances = []
    for index, left in enumerate(usable):
        for right in usable[index + 1:]:
            lc, rc = left["counts"], right["counts"]
            lt, rt = sum(lc.values()), sum(rc.values())
            keys = set(lc) | set(rc)
            distances.append(0.5 * sum(abs(lc.get(k, 0) / lt - rc.get(k, 0) / rt) for k in keys))
    return round(mean(distances), 6) if distances else None


def _aggregate(sessions: list[dict]) -> dict:
    metrics = {}
    for field in (*METRIC_FIELDS, "ending_hp"):
        values = [_number(_mapping(item.get("metrics")).get(field)) for item in sessions]
        metrics[field] = _mean_interval([value for value in values if value is not None])
    decisions = [item.get("decision_quality", {}) for item in sessions]
    action_counts, strategy_counts, context_counts = Counter(), Counter(), Counter()
    transitions, decision_count = 0, 0
    evaluator_matches, evaluator_eligible = 0, 0
    context_action_profiles, context_strategy_profiles = defaultdict(Counter), defaultdict(Counter)
    checkpoint_metrics, seed_metrics = defaultdict(list), defaultdict(list)
    stability_values, adaptation_values = [], []
    for decision in decisions:
        action_counts.update(_mapping(decision.get("action_distribution")).get("counts", {}))
        strategy_counts.update(_mapping(decision.get("strategy_distribution")).get("counts", {}))
        context_counts.update(_mapping(decision.get("context_distribution")).get("counts", {}))
        for context, profile in _mapping(decision.get("context_action_profiles")).items():
            context_action_profiles[context].update(_mapping(profile).get("counts", {}))
        for context, profile in _mapping(decision.get("context_strategy_profiles")).items():
            context_strategy_profiles[context].update(_mapping(profile).get("counts", {}))
        if decision.get("strategy_stability") is not None: stability_values.append(float(decision["strategy_stability"]))
        if decision.get("context_adaptation_score") is not None: adaptation_values.append(float(decision["context_adaptation_score"]))
        transitions += int(decision.get("strategy_transitions") or 0)
        decision_count += int(decision.get("decision_count") or 0)
        if decision.get("evaluator_matched") is not None and decision.get("evaluator_eligible") is not None:
            evaluator_matches += int(decision["evaluator_matched"])
            evaluator_eligible += int(decision["evaluator_eligible"])
    return {
        "match_count": len(sessions),
        "metrics": metrics,
        "strategy_diversity": _distribution_from_counts(strategy_counts),
        "action_diversity": _distribution_from_counts(action_counts),
        "context_diversity": _distribution_from_counts(context_counts),
        "strategy_transition_rate": _wilson(transitions, decision_count),
        "evaluator_match_rate": _wilson(evaluator_matches, evaluator_eligible),
        "decision_count": decision_count,
        "context_action_profiles": {key: _distribution_from_counts(value) for key, value in sorted(context_action_profiles.items())},
        "context_strategy_profiles": {key: _distribution_from_counts(value) for key, value in sorted(context_strategy_profiles.items())},
        "strategy_stability_mean": mean(stability_values) if stability_values else None,
        "context_adaptation_mean": mean(adaptation_values) if adaptation_values else None,
    }


def _regressions(sessions: list[dict], min_samples: int = 3) -> list[dict]:
    """Compare chronological first/last windows, requiring evidence and effect size."""
    ordered = sorted(sessions, key=lambda item: (item.get("created_at", ""), item.get("session_id", "")))
    if len(ordered) < min_samples * 2:
        return []
    width = max(min_samples, len(ordered) // 3)
    baseline, recent = ordered[:width], ordered[-width:]
    findings = []
    for metric, direction, threshold in (
        ("placement", -1, 0.5), ("survival_round", 1, 1.0),
        ("board_strength", 1, 0.1), ("ending_gold", 0, 5.0),
        ("economy_gold_mean", 0, 5.0), ("economy_spend_mean", 0, 2.0),
        ("economy_level_mean", 0, 0.5), ("economy_reroll_mean", 0, 1.0),
        ("purchases", 0, 2.0), ("pair_count", 0, 1.0),
        ("composition_changes", 0, 1.0), ("strategy_entropy", 1, 0.15),
        ("action_entropy", 1, 0.15), ("strategy_stability", 1, 0.15),
        ("context_adaptation_score", 1, 0.15),
        ("reward_total", 1, 0.1), ("evaluator_match_rate", 0, 0.05),
    ):
        before = [_number(_mapping(item.get("metrics")).get(metric)) for item in baseline]
        after = [_number(_mapping(item.get("metrics")).get(metric)) for item in recent]
        before = [value for value in before if value is not None]
        after = [value for value in after if value is not None]
        if len(before) < min_samples or len(after) < min_samples:
            continue
        delta = mean(after) - mean(before)
        adverse = delta < -threshold if direction == 1 else delta > threshold if direction == -1 else abs(delta) > threshold
        if adverse:
            findings.append({
                "metric": metric, "classification": "regression_candidate",
                "baseline_n": len(before), "recent_n": len(after),
                "baseline_mean": round(mean(before), 6), "recent_mean": round(mean(after), 6),
                "delta": round(delta, 6),
                "interpretation": "distribution shift; not proof of causality",
            })
    return findings


def build_longitudinal_audit(sessions: list[dict], diagnostics: list[dict] | None = None) -> dict:
    """Group only compatible runs; incomplete identities are isolated per run."""
    groups: dict[str, list[dict]] = defaultdict(list)
    incompatible = []
    for session in sessions:
        compatibility = _mapping(session.get("compatibility"))
        fingerprint = compatibility.get("fingerprint")
        missing = compatibility.get("missing_fields") or []
        if not fingerprint or missing:
            incompatible.append({
                "session_id": session.get("session_id"),
                "run_id": session.get("run_id"),
                "missing_fields": list(missing),
                "reason": "compatibility identity incomplete; excluded from pooled comparisons",
            })
            continue
        groups[str(fingerprint)].append(session)
    group_reports = []
    checkpoint_comparisons, seed_comparisons = [], []
    for fingerprint, members in sorted(groups.items()):
        for dimension, target in (("checkpoint_id", checkpoint_comparisons), ("seed", seed_comparisons)):
            buckets = defaultdict(list)
            for member in members:
                value = member.get(dimension)
                if value not in (None, "", "unknown"):
                    buckets[str(value)].append(member)
            for value, bucket in sorted(buckets.items()):
                target.append({"compatibility_fingerprint": fingerprint, "dimension": dimension,
                               "value": value, "match_count": len(bucket),
                               "aggregate": _aggregate(bucket)})
        group_reports.append({
            "compatibility_fingerprint": fingerprint,
            "compatibility": members[0]["compatibility"]["identity"],
            "run_count": len({item.get("run_id") for item in members}),
            "seed_count": len({str(item.get("seed")) for item in members if item.get("seed") is not None}),
            "aggregate": _aggregate(members),
            "regressions": _regressions(members),
            "sessions": [{
                "session_id": item.get("session_id"), "run_id": item.get("run_id"),
                "checkpoint_id": item.get("checkpoint_id"), "seed": item.get("seed"),
                "created_at": item.get("created_at"), "metrics": item.get("metrics"),
                "decision_quality": item.get("decision_quality"),
            } for item in sorted(members, key=lambda value: (value.get("created_at", ""), value.get("session_id", "")))],
        })
    return {
        "schema_version": SCHEMA_VERSION,
        "session_count": len(sessions),
        "compatible_group_count": len(group_reports),
        "excluded_session_count": len(incompatible),
        "groups": group_reports,
        "checkpoint_comparisons": checkpoint_comparisons,
        "seed_comparisons": seed_comparisons,
        "excluded_sessions": incompatible,
        "diagnostics": list(diagnostics or []),
        "limitations": [
            "Colocação e sobrevivência descrevem resultados realizados, não qualidade ex-ante das decisões.",
            "A concordância com o Evaluator é somente comparação e nunca alvo de treinamento do PPO.",
            "Intervalos de 95% são aproximações normais para médias e intervalos de Wilson para taxas.",
            "Candidatos a regressão indicam mudanças de distribuição, não prova de causalidade; inspecione amostra e compatibilidade.",
            "Métricas ausentes permanecem indisponíveis e nunca são imputadas como zero.",
        ],
    }


def format_longitudinal_markdown(report: dict) -> str:
    lines = [
        "# Auditoria longitudinal de aprendizado",
        "",
        f"- Sessões encontradas: **{report.get('session_count', 0)}**",
        f"- Grupos compatíveis: **{report.get('compatible_group_count', 0)}**",
        f"- Sessões excluídas por identidade incompleta: **{report.get('excluded_session_count', 0)}**",
        "",
        "> Resultados realizados e qualidade ex-ante das decisões são dimensões separadas. "
        "Concordância com o Evaluator é somente comparação, nunca supervisão do PPO.",
        "",
    ]
    for index, group in enumerate(report.get("groups", []), 1):
        aggregate = _mapping(group.get("aggregate"))
        lines.extend([
            f"## Grupo {index}: {group.get('compatibility_fingerprint', '')[:12]}",
            "",
            f"- Partidas: {aggregate.get('match_count', 0)}",
            f"- Runs: {group.get('run_count', 0)} · seeds: {group.get('seed_count', 0)}",
            "",
            "### Resultados por partida (média e IC 95% aproximado)",
            "",
            "| Métrica | n | Média | IC 95% |",
            "|---|---:|---:|---:|",
        ])
        for metric, values in _mapping(aggregate.get("metrics")).items():
            interval = "—"
            if values.get("ci95_low") is not None:
                interval = f"{values['ci95_low']} a {values['ci95_high']}"
            average = "—" if values.get("mean") is None else str(values["mean"])
            lines.append(f"| {metric} | {values.get('n', 0)} | {average} | {interval} |")
        lines.extend([
            "",
            "### Qualidade ex-ante / comportamento da policy",
            "",
            f"- Decisões observadas: {aggregate.get('decision_count', 0)}",
            f"- Diversidade de estratégias (entropia): {_mapping(aggregate.get('strategy_diversity')).get('entropy_bits')}",
            f"- Diversidade de ações (entropia): {_mapping(aggregate.get('action_diversity')).get('entropy_bits')}",
            f"- Taxa de transição estratégica: {_mapping(aggregate.get('strategy_transition_rate')).get('rate')}",
            f"- Concordância PPO × Evaluator: {_mapping(aggregate.get('evaluator_match_rate')).get('rate')}",
            f"- Estabilidade estratégica média: {aggregate.get('strategy_stability_mean')}",
            f"- Adaptação contextual (distância TV entre perfis): {aggregate.get('context_adaptation_mean')}",
            "- Perfis por contexto (ações/estratégias) são exibidos no JSON do relatório para inspeção.",
            f"- Estabilidade estratégica média: {aggregate.get('strategy_stability_mean')}",
            f"- Adaptação contextual (distância TV entre perfis): {aggregate.get('context_adaptation_mean')}",
            "- Perfis por contexto (ações/estratégias) são exibidos no JSON do relatório para inspeção.",
            "",
            "### Candidatos a regressão / mudança de distribuição",
            "",
        ])
        findings = group.get("regressions", [])
        if not findings:
            lines.append("- Nenhuma mudança acima dos limiares foi detectada com amostra suficiente.")
        else:
            for finding in findings:
                lines.append(
                    f"- **{finding['metric']}**: {finding['baseline_mean']} → {finding['recent_mean']} "
                    f"(Δ {finding['delta']}; n={finding['baseline_n']}/{finding['recent_n']}). "
                    "Candidato, não conclusão causal."
                )
        lines.append("")
    for label, comparisons in (("Comparações por checkpoint", report.get("checkpoint_comparisons", [])),
                              ("Comparações por seed", report.get("seed_comparisons", []))):
        if comparisons:
            lines.extend([f"## {label}", "", "| Identificador | Partidas | Colocação média | Entropia estratégica |", "|---|---:|---:|---:|"])
            for item in comparisons:
                aggregate = _mapping(item.get("aggregate"))
                placement = _mapping(_mapping(aggregate.get("metrics")).get("placement")).get("mean")
                entropy = _mapping(aggregate.get("strategy_diversity")).get("normalized_entropy")
                lines.append(f"| {item.get('value')} | {item.get('match_count')} | {placement} | {entropy} |")
            lines.append("")
    for label, comparisons in (("Comparações por checkpoint", report.get("checkpoint_comparisons", [])),
                              ("Comparações por seed", report.get("seed_comparisons", []))):
        if comparisons:
            lines.extend([f"## {label}", "", "| Identificador | Partidas | Colocação média | Entropia estratégica |", "|---|---:|---:|---:|"])
            for item in comparisons:
                aggregate = _mapping(item.get("aggregate"))
                placement = _mapping(_mapping(aggregate.get("metrics")).get("placement")).get("mean")
                entropy = _mapping(aggregate.get("strategy_diversity")).get("normalized_entropy")
                lines.append(f"| {item.get('value')} | {item.get('match_count')} | {placement} | {entropy} |")
            lines.append("")
    if report.get("excluded_sessions"):
        lines.extend(["## Sessões não comparáveis", ""])
        for item in report["excluded_sessions"]:
            lines.append(f"- {item.get('session_id') or item.get('run_id')}: "
                         f"identidade incompleta ({', '.join(item.get('missing_fields', []))}).")
        lines.append("")
    if report.get("diagnostics"):
        lines.extend(["## Entradas ignoradas", ""])
        for item in report["diagnostics"]:
            lines.append(f"- {item.get('path')}: {item.get('status')} — {item.get('reason')}")
        lines.append("")
    lines.extend(["## Limitações", ""] + [f"- {item}" for item in report.get("limitations", [])])
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Aggregate compatible TFT Viewer sessions longitudinally.")
    parser.add_argument("root", type=Path, help="Directory containing run_manifest.json and session summaries")
    parser.add_argument("--output", type=Path, default=None, help="Markdown output path (default: stdout)")
    args = parser.parse_args(argv)
    sessions, diagnostics = load_sessions(args.root)
    report = build_longitudinal_audit(sessions, diagnostics)
    markdown = format_longitudinal_markdown(report)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        temporary = args.output.with_name(args.output.name + ".tmp")
        temporary.write_text(markdown, encoding="utf-8")
        temporary.replace(args.output)
    else:
        print(markdown, end="")
    return 0 if sessions else 2


if __name__ == "__main__":
    raise SystemExit(main())
