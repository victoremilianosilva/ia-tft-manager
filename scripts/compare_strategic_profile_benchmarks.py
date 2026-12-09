#!/usr/bin/env python3
"""Compare two repeated PPO profiles, including native strategic-profile counters."""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

CONFIG_KEYS = (
    "seed", "seeds", "repeats", "updates", "lobby_counts",
    "players_per_lobby", "rollout_steps", "batch_size", "ppo_epochs",
    "device", "ppo_enabled", "semantic_batch_enabled",
)
TIMINGS = (
    "training_wall_ms", "mean_step_ms", "player_decisions_per_second",
    "ppo.update_total", "ppo.compute_loss", "policy.evaluate_actions",
    "policy.encode", "policy.gru_cell", "policy.candidate_features",
    "policy.critic_value", "optimizer.step", "native.ppo_input.batch",
    "native.ppo_input.adapt", "vector.step_total",
    "audit.temporal_attribution", "audit.action_efficiency",
)
COUNTERS = (
    "calls", "total_nanoseconds", "before_calls", "before_nanoseconds",
    "after_calls", "after_nanoseconds", "candidate_evaluations",
    "trait_recalculations",
)


def stats(values):
    values = [float(value) for value in values if value is not None]
    if not values:
        return {"count": 0, "mean": None, "median": None, "stdev": None}
    return {
        "count": len(values),
        "mean": round(statistics.fmean(values), 3),
        "median": round(statistics.median(values), 3),
        "stdev": round(statistics.stdev(values), 3) if len(values) > 1 else 0.0,
    }


def delta_percent(before, after):
    if before in (None, 0) or after is None:
        return None
    return round((float(after) / float(before) - 1.0) * 100.0, 3)


def load(path):
    report = json.loads(path.read_text(encoding="utf-8"))
    if report.get("schema_version") != 2:
        raise ValueError(f"Unsupported schema in {path}: {report.get('schema_version')}")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path, required=True, help="Profile from the pre-#692 revision.")
    parser.add_argument("--after", type=Path, required=True, help="Profile from the post-#692 revision.")
    parser.add_argument("--output", type=Path, required=True, help="Output directory.")
    args = parser.parse_args()

    before, after = load(args.before), load(args.after)
    before_config = {key: before["configuration"].get(key) for key in CONFIG_KEYS}
    after_config = {key: after["configuration"].get(key) for key in CONFIG_KEYS}
    if before_config != after_config:
        raise ValueError("Workload configurations differ; comparison is invalid.")
    if before.get("system") != after.get("system") or before.get("build") != after.get("build"):
        raise ValueError("System/build differ; run both revisions on the same machine and toolchain.")

    def index(report):
        result = {}
        for run in report["runs"]:
            key = (int(run["lobbies"]), int(run["seed"]))
            if key in result:
                raise ValueError(f"Duplicate run: {key}")
            if not run.get("native_strategic_profile_metrics", {}).get("available"):
                raise ValueError(f"Native strategic metrics unavailable for {key}.")
            result[key] = run
        return result

    old_runs, new_runs = index(before), index(after)
    if set(old_runs) != set(new_runs):
        raise ValueError("Before/after repeat matrices differ.")
    for key in old_runs:
        if old_runs[key].get("effective_config") != new_runs[key].get("effective_config"):
            raise ValueError(f"Effective PPO configuration differs for {key}.")

    lobby_counts = sorted(before_config["lobby_counts"])
    seeds = before_config["seeds"]
    results = []
    for lobby_count in lobby_counts:
        keys = [(lobby_count, int(seed)) for seed in seeds]
        old_group = [old_runs[key] for key in keys]
        new_group = [new_runs[key] for key in keys]
        row = {"lobbies": lobby_count, "timings": {}, "native_counters": {}}

        for metric in TIMINGS:
            def value(run):
                if metric in ("training_wall_ms", "mean_step_ms", "player_decisions_per_second"):
                    return run.get(metric)
                return run.get("timings", {}).get(metric, {}).get("total_ms")
            old_stats = stats([value(run) for run in old_group])
            new_stats = stats([value(run) for run in new_group])
            row["timings"][metric] = {
                "before": old_stats,
                "after": new_stats,
                "delta_percent": delta_percent(old_stats["median"], new_stats["median"]),
            }

        for lobby_index in range(lobby_count):
            lobby_row = {"lobby_index": lobby_index, "metrics": {}}
            for metric in COUNTERS:
                old_values = [
                    run["native_strategic_profile_metrics"]["per_lobby"][lobby_index][metric]
                    for run in old_group
                ]
                new_values = [
                    run["native_strategic_profile_metrics"]["per_lobby"][lobby_index][metric]
                    for run in new_group
                ]
                old_stats, new_stats = stats(old_values), stats(new_values)
                lobby_row["metrics"][metric] = {
                    "before": old_stats,
                    "after": new_stats,
                    "delta_percent": delta_percent(old_stats["median"], new_stats["median"]),
                }
            row["native_counters"][str(lobby_index)] = lobby_row["metrics"]

        def totals(group, field):
            return stats([
                run["native_strategic_profile_metrics"]["totals"][field]
                for run in group
            ])
        row["native_totals"] = {
            metric: {
                "before": totals(old_group, metric),
                "after": totals(new_group, metric),
                "delta_percent": delta_percent(
                    totals(old_group, metric)["median"],
                    totals(new_group, metric)["median"],
                ),
            }
            for metric in COUNTERS
        }
        results.append(row)

    report = {
        "schema_version": 1,
        "benchmark": "tft.strategic-profile.before-after",
        "before_revision": before.get("revision"),
        "after_revision": after.get("revision"),
        "configuration": before_config,
        "system": before.get("system"),
        "build": before.get("build"),
        "lobbies": results,
        "interpretation": (
            "Positive timing delta means slower after; positive throughput delta means faster. "
            "Native counters are cumulative per run and must be interpreted per lobby and per decision."
        ),
    }
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "comparison.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8"
    )
    lines = [
        "# Strategic profile benchmark comparison",
        "",
        f"- Before revision: `{report['before_revision']}`",
        f"- After revision: `{report['after_revision']}`",
        f"- Seeds: {seeds}; repeats: {before_config['repeats']}",
        f"- Workload: updates={before_config['updates']}, rollout_steps={before_config['rollout_steps']}, "
        f"batch_size={before_config['batch_size']}, ppo_epochs={before_config['ppo_epochs']}, "
        f"lobbies={lobby_counts}",
        "",
    ]
    for row in results:
        lines.extend([
            f"## {row['lobbies']} lobby/lobbies",
            "",
            "| Metric | Before median | After median | Δ |",
            "|---|---:|---:|---:|",
        ])
        for metric, values in row["timings"].items():
            old = values["before"]["median"]
            new = values["after"]["median"]
            delta = values["delta_percent"]
            lines.append(f"| {metric} | {old if old is not None else '—'} | {new if new is not None else '—'} | {delta if delta is not None else '—'}% |")
        lines.extend(["", "### Native strategic counters", "", "| Counter | Before total median | After total median | Δ |", "|---|---:|---:|---:|"])
        for metric, values in row["native_totals"].items():
            old = values["before"]["median"]
            new = values["after"]["median"]
            delta = values["delta_percent"]
            lines.append(f"| {metric} | {old} | {new} | {delta if delta is not None else '—'}% |")
        lines.append("")
    (args.output / "comparison.md").write_text("\\n".join(lines) + "\\n", encoding="utf-8")


if __name__ == "__main__":
    main()
