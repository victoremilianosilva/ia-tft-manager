#!/usr/bin/env python3
"""Compare repeated native PPO profiles and require functional parity."""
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
PRIMARY_METRICS = (
    ("initialization_ms", "Trainer initialization (ms)", "lower"),
    ("training_wall_ms", "Training wall (ms)", "lower"),
    ("mean_step_ms", "Mean step (ms)", "lower"),
    ("player_decisions_per_second", "Player decisions/s", "higher"),
    ("process_cpu_ms", "Process CPU (ms)", "lower"),
    ("rss_before_bytes", "RSS before (bytes)", "lower"),
    ("rss_after_bytes", "RSS after (bytes)", "lower"),
    ("rss_delta_bytes", "RSS delta (bytes)", "lower"),
    ("native_heap_used_before_bytes", "Native heap before (bytes)", "lower"),
    ("native_heap_used_after_bytes", "Native heap after (bytes)", "lower"),
    ("native_heap_used_delta_bytes", "Native heap delta (bytes)", "lower"),
    ("python_tracemalloc_peak_bytes", "Python traced peak (bytes)", "lower"),
    ("python_live_traced_blocks", "Python live traced blocks", "lower"),
    ("rollout_tensor_bytes_copied", "Rollout tensor bytes copied", "lower"),
    ("native_transport_buffer_count", "Native transport buffers", "lower"),
    ("native_transport_buffer_bytes", "Native transport buffer bytes", "lower"),
)
TIMING_METRICS = (
    "binding.reset",
    "binding.step",
    "binding.step_array_autoreset",
    "wrapper.step",
    "wrapper.consume_step_result",
    "vector.step_total",
    "native.ppo_input.batch",
    "native.ppo_input.adapt",
    "actions.prepare_native_batch",
    "policy.get_action",
    "policy.evaluate_actions",
    "rollout.add",
    "rollout.recurrent_batches",
    "rollout.gae",
    "policy.encode",
    "policy.gru_cell",
    "policy.candidate_features",
    "policy.item_state_features",
    "policy.critic_value",
    "audit.temporal_attribution",
    "audit.action_efficiency",
    "native.strategic_profile.capture",
    "native.strategic_profile.before",
    "native.strategic_profile.after",
    "ppo.update_total",
    "ppo.compute_loss",
    "optimizer.step",
)
PERCENTILES = ("median_ms", "p95_ms", "p99_ms")
FUNCTIONAL_FIELDS = (
    "actions", "logprobs", "rewards", "dones", "obs", "values", "masks",
    "advantages", "returns", "trajectory_valid", "optimization_valid",
    "semantic.numeric", "semantic.champion_ids", "semantic.trait_ids",
    "semantic.contract_hash", "native.decision_hashes", "native.next_hashes",
)
REQUIRED_FUNCTIONAL_FIELDS = (
    "actions", "logprobs", "rewards", "dones", "obs", "values", "masks",
    "advantages", "returns", "trajectory_valid", "optimization_valid",
    "semantic.numeric", "semantic.champion_ids", "semantic.trait_ids",
    "semantic.contract_hash", "native.decision_hashes", "native.next_hashes",
)


def load_report(path: Path):
    report = json.loads(path.read_text(encoding="utf-8"))
    if report.get("schema_version") != 2:
        raise ValueError(f"Unsupported profile schema in {path}: {report.get('schema_version')}")
    return report


def pct_change(current, reference):
    if current is None or reference is None or reference == 0:
        return None
    return (float(current) / float(reference) - 1.0) * 100.0


def aggregate(values):
    numbers = [float(value) for value in values if value is not None]
    if not numbers:
        return {"count": 0, "mean": None, "median": None, "stdev": None, "min": None, "max": None}
    return {
        "count": len(numbers),
        "mean": round(statistics.fmean(numbers), 3),
        "median": round(statistics.median(numbers), 3),
        "stdev": round(statistics.stdev(numbers), 3) if len(numbers) > 1 else 0.0,
        "min": round(min(numbers), 3),
        "max": round(max(numbers), 3),
    }


def fmt(value):
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:,.2f}"
    return f"{value:,}"


def fmt_pct(value):
    return "—" if value is None else f"{value:+.1f}%"


def fmt_stats(stats):
    if not stats or stats.get("count", 0) == 0:
        return "—"
    return (
        f"{fmt(stats['median'])} "
        f"({fmt(stats['mean'])} ± {fmt(stats['stdev'])}; n={stats['count']})"
    )


def functional_hash(run, field):
    if field in ("initial_policy_state_sha256", "final_policy_state_sha256"):
        return run.get(field)
    return run.get("functional_trace", {}).get(field, {}).get("sha256")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True, help="573-1 profile JSON")
    parser.add_argument("--previous", type=Path, required=True, help="Immediately previous 589 profile JSON")
    parser.add_argument("--current", type=Path, required=True, help="Final 590 profile JSON")
    parser.add_argument("--output", type=Path, required=True, help="Output directory")
    parser.add_argument("--max-regression-percent", type=float, default=10.0)
    args = parser.parse_args()

    reports = {
        "573-1": load_report(args.baseline),
        "589": load_report(args.previous),
        "590": load_report(args.current),
    }
    configs = [
        {key: report["configuration"].get(key) for key in CONFIG_KEYS}
        for report in reports.values()
    ]
    if any(config != configs[0] for config in configs[1:]):
        raise ValueError("Profile workload configurations differ; comparisons would not be valid.")

    environments = {
        name: {"system": report.get("system", {}), "build": report.get("build", {})}
        for name, report in reports.items()
    }
    environment_values = list(environments.values())
    if any(value != environment_values[0] for value in environment_values[1:]):
        raise ValueError("Runner, Python, PyTorch, compiler or CMake environment differs across revisions.")

    lobby_counts = sorted(configs[0]["lobby_counts"])
    seeds = [int(seed) for seed in configs[0]["seeds"]]
    expected_pairs = {(int(lobbies), seed) for lobbies in lobby_counts for seed in seeds}
    by_revision = {}
    for revision, report in reports.items():
        runs = {}
        for run in report["runs"]:
            key = (int(run["lobbies"]), int(run["seed"]))
            if key in runs:
                raise ValueError(f"{revision} contains duplicate run for lobbies/seed {key}.")
            runs[key] = run
        if set(runs) != expected_pairs:
            missing = sorted(expected_pairs - set(runs))
            extra = sorted(set(runs) - expected_pairs)
            raise ValueError(f"{revision} repeat matrix mismatch; missing={missing}, extra={extra}.")
        by_revision[revision] = runs

    for key in sorted(expected_pairs):
        effective_configs = [
            by_revision[revision][key].get("effective_config")
            for revision in reports
        ]
        if any(config is None for config in effective_configs):
            raise ValueError(f"Missing effective TrainingConfig for lobbies/seed {key}.")
        if any(config != effective_configs[0] for config in effective_configs[1:]):
            raise ValueError(
                f"Effective PPO TrainingConfig differs across revisions for {key}: "
                f"{effective_configs}"
            )

    required_ppo_metrics = (
        "rollout.add", "rollout.gae", "ppo.update_total",
        "ppo.compute_loss", "optimizer.step",
    )
    for revision, runs in by_revision.items():
        for key, run in runs.items():
            missing = [
                metric for metric in required_ppo_metrics
                if run.get("timings", {}).get(metric, {}).get("calls", 0) <= 0
            ]
            if missing:
                raise ValueError(
                    f"{revision} did not execute the complete PPO path for {key}: "
                    + ", ".join(missing)
                )
    for key, run in by_revision["590"].items():
        missing = [
            metric for metric in (
                "native.ppo_input.batch", "native.ppo_input.adapt",
                "actions.prepare_native_batch",
            )
            if run.get("timings", {}).get(metric, {}).get("calls", 0) <= 0
        ]
        if missing:
            raise ValueError(
                f"590 did not use the direct native PPO path for {key}: " + ", ".join(missing)
            )
        if run.get("native_transport_buffer_count", 0) <= 0:
            raise ValueError(f"590 did not report native transport buffers for {key}.")
        if run.get("rollout_tensor_bytes_copied", 0) <= 0:
            raise ValueError(f"590 did not report RolloutBuffer copy volume for {key}.")

    rows = []
    regressions = []
    for lobbies in lobby_counts:
        groups = {
            revision: [by_revision[revision][(lobbies, seed)] for seed in seeds]
            for revision in reports
        }
        for metric_key, label, direction in PRIMARY_METRICS:
            stats = {
                revision: aggregate([run.get(metric_key) for run in groups[revision]])
                for revision in reports
            }
            median_previous = stats["589"]["median"]
            median_baseline = stats["573-1"]["median"]
            median_current = stats["590"]["median"]
            delta_previous = pct_change(median_current, median_previous)
            delta_baseline = pct_change(median_current, median_baseline)
            rows.append({
                "lobbies": lobbies,
                "metric": label,
                "baseline_573_1": stats["573-1"],
                "previous_589": stats["589"],
                "current_590": stats["590"],
                "delta_vs_589_percent": delta_previous,
                "delta_vs_573_1_percent": delta_baseline,
                "direction": direction,
            })
            if metric_key in {"training_wall_ms", "mean_step_ms"}:
                for reference_name, delta in (("589", delta_previous), ("573-1", delta_baseline)):
                    if delta is not None and delta > args.max_regression_percent:
                        regressions.append({
                            "lobbies": lobbies,
                            "metric": label,
                            "reference": reference_name,
                            "regression_percent": round(delta, 3),
                        })

        for timing in TIMING_METRICS:
            for percentile in PERCENTILES:
                stats = {
                    revision: aggregate([
                        run.get("timings", {}).get(timing, {}).get(percentile)
                        for run in groups[revision]
                    ])
                    for revision in reports
                }
                if not any(value["count"] for value in stats.values()):
                    continue
                rows.append({
                    "lobbies": lobbies,
                    "metric": f"{timing} {percentile.removesuffix('_ms')}",
                    "baseline_573_1": stats["573-1"],
                    "previous_589": stats["589"],
                    "current_590": stats["590"],
                    "delta_vs_589_percent": pct_change(
                        stats["590"]["median"], stats["589"]["median"]
                    ),
                    "delta_vs_573_1_percent": pct_change(
                        stats["590"]["median"], stats["573-1"]["median"]
                    ),
                    "direction": "lower",
                })

    functional_parity = []
    functional_mismatches = []
    compared_fields = list(FUNCTIONAL_FIELDS) + [
        "initial_policy_state_sha256",
        "final_policy_state_sha256",
    ]
    for lobbies, seed in sorted(expected_pairs):
        run_group = {
            revision: by_revision[revision][(lobbies, seed)]
            for revision in reports
        }
        for field in compared_fields:
            hashes = {
                revision: functional_hash(run, field)
                for revision, run in run_group.items()
            }
            available = [value for value in hashes.values() if value]
            if not available:
                status = "not_available"
            elif len(available) != len(hashes):
                status = "not_comparable"
            elif len(set(available)) == 1:
                status = "match"
            else:
                status = "mismatch"
            row = {
                "lobbies": lobbies,
                "seed": seed,
                "field": field,
                "status": status,
                "hashes": hashes,
            }
            functional_parity.append(row)
            if status == "mismatch" or (
                field in REQUIRED_FUNCTIONAL_FIELDS and status != "match"
            ) or (
                field in ("initial_policy_state_sha256", "final_policy_state_sha256")
                and status != "match"
            ):
                functional_mismatches.append(row)

    execution_modes = {
        revision: {
            str(lobbies): sorted({
                run.get("lobby_execution", "unknown")
                for seed in seeds
                for run in [by_revision[revision][(lobbies, seed)]]
            })
            for lobbies in lobby_counts
        }
        for revision in reports
    }
    summary = {
        "schema_version": 2,
        "benchmark": "tft.native-ppo-cutover.repeated-comparison",
        "revisions": {name: report.get("revision") for name, report in reports.items()},
        "configuration": configs[0],
        "effective_ppo_config": by_revision["590"][sorted(expected_pairs)[0]]["effective_config"],
        "environment": environments,
        "execution_modes": execution_modes,
        "max_regression_percent": args.max_regression_percent,
        "repeat_count": len(seeds),
        "rows": rows,
        "functional_parity": functional_parity,
        "functional_mismatches": functional_mismatches,
        "regressions_over_threshold": regressions,
    }

    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    markdown = [
        "# Native PPO final benchmark",
        "",
        f"- 573-1 baseline: {summary['revisions']['573-1']}",
        f"- Immediately previous #589: {summary['revisions']['589']}",
        f"- Final #590: {summary['revisions']['590']}",
        f"- Seeds: {seeds} ({len(seeds)} independent repeats per lobby count)",
        f"- Configuration: updates={configs[0]['updates']}, rollout_steps={configs[0]['rollout_steps']}, "
        f"batch_size={configs[0]['batch_size']}, ppo_epochs={configs[0]['ppo_epochs']}, "
        f"lobbies={lobby_counts}, device={configs[0]['device']}",
        "- Effective PPO config: " + json.dumps(summary["effective_ppo_config"], sort_keys=True),
        f"- Runner: {environment_values[0]['system'].get('runner_os')} / "
        f"{environment_values[0]['system'].get('runner_image_os')} "
        f"{environment_values[0]['system'].get('runner_image_version')}",
        f"- Compiler: {environment_values[0]['build'].get('cxx_compiler')}",
        f"- CMake: {environment_values[0]['build'].get('cmake')}",
        "",
        "All revisions were profiled sequentially on the same GitHub Actions runner with the same profiler, "
        "compiler, Release build type, workload and seed set. Lobby execution mode is reported separately "
        "because it is the implementation dimension being measured.",
        "",
    ]
    for lobbies in lobby_counts:
        markdown.extend([
            f"## {lobbies} lobby/lobbies",
            "",
            "| Metric | 573-1 median (mean ± SD) | #589 median (mean ± SD) | #590 median (mean ± SD) | Δ vs #589 | Δ vs 573-1 |",
            "|---|---:|---:|---:|---:|---:|",
        ])
        for row in rows:
            if row["lobbies"] != lobbies:
                continue
            markdown.append(
                f"| {row['metric']} | {fmt_stats(row['baseline_573_1'])} | "
                f"{fmt_stats(row['previous_589'])} | {fmt_stats(row['current_590'])} | "
                f"{fmt_pct(row['delta_vs_589_percent'])} | "
                f"{fmt_pct(row['delta_vs_573_1_percent'])} |"
            )
        markdown.append("")

    markdown.extend([
        "## Functional determinism",
        "",
        "| Lobbies | Seed | Field | Result |",
        "|---:|---:|---|---|",
    ])
    for row in functional_parity:
        markdown.append(
            f"| {row['lobbies']} | {row['seed']} | {row['field']} | {row['status']} |"
        )
    markdown.extend([
        "",
        "## Regression and parity gates",
        "",
        f"Allowed measurement tolerance: {args.max_regression_percent:.1f}% for median training wall and mean step time.",
    ])
    if regressions:
        markdown.append("")
        markdown.append("**Performance regressions above tolerance:**")
        for item in regressions:
            markdown.append(
                f"- {item['lobbies']} lobby/lobbies, {item['metric']} vs "
                f"{item['reference']}: +{item['regression_percent']:.1f}%"
            )
    else:
        markdown.extend(["", "No training wall/step-time regression exceeded the configured tolerance."])
    if functional_mismatches:
        markdown.append("")
        markdown.append("**Functional mismatches or missing required hashes:**")
        for item in functional_mismatches:
            markdown.append(
                f"- {item['lobbies']} lobby/lobbies, seed {item['seed']}, "
                f"{item['field']}: {item['status']}"
            )
    else:
        markdown.extend(["", "Required action/reward/done and policy-state hashes match across all revisions."])
    (args.output / "summary.md").write_text("\n".join(markdown) + "\n", encoding="utf-8")

    if regressions or functional_mismatches:
        raise SystemExit(
            f"Benchmark gate failed: {len(regressions)} performance regression(s), "
            f"{len(functional_mismatches)} functional mismatch(es)."
        )
    print(f"Native PPO repeated benchmark comparison written to {args.output}")


if __name__ == "__main__":
    main()
