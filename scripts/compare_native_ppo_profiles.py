#!/usr/bin/env python3
"""Compare the final native PPO profile with 589 and the 573-1 performance baseline."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


CONFIG_KEYS = (
    "seed", "updates", "lobby_counts", "players_per_lobby",
    "rollout_steps", "batch_size", "ppo_epochs", "device",
    "ppo_enabled", "lobby_execution",
)
PRIMARY_METRICS = (
    ("training_wall_ms", "Training wall (ms)", "lower"),
    ("mean_step_ms", "Mean step (ms)", "lower"),
    ("player_decisions_per_second", "Player decisions/s", "higher"),
    ("process_cpu_ms", "Process CPU (ms)", "lower"),
    ("rss_after_bytes", "RSS after (bytes)", "lower"),
    ("native_heap_used_after_bytes", "Native heap used (bytes)", "lower"),
    ("python_tracemalloc_peak_bytes", "Python traced peak (bytes)", "lower"),
    ("python_live_traced_blocks", "Python live traced blocks", "lower"),
    ("rollout_tensor_bytes_copied", "Rollout tensor bytes copied", "lower"),
    ("native_transport_buffer_count", "Native transport buffers", "lower"),
    ("native_transport_buffer_bytes", "Native transport buffer bytes", "lower"),
)
TIMING_METRICS = (
    "vector.step_total",
    "wrapper.consume_step_result",
    "native.ppo_input.batch",
    "native.ppo_input.adapt",
    "actions.prepare_native_batch",
    "rollout.add",
    "rollout.gae",
    "ppo.update_total",
    "ppo.compute_loss",
    "optimizer.step",
    "policy.get_action",
)
PERCENTILES = ("p50_ms", "p95_ms", "p99_ms")


def load_report(path: Path):
    report = json.loads(path.read_text(encoding="utf-8"))
    if report.get("schema_version") != 2:
        raise ValueError(f"Unsupported profile schema in {path}: {report.get('schema_version')}")
    return report


def pct_change(current, reference):
    if current is None or reference is None or reference == 0:
        return None
    return (float(current) / float(reference) - 1.0) * 100.0


def fmt(value):
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:,.2f}"
    return f"{value:,}"


def fmt_pct(value):
    return "—" if value is None else f"{value:+.1f}%"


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
        raise ValueError("Profile configurations differ; comparisons would not be valid.")

    by_revision = {
        name: {int(run["lobbies"]): run for run in report["runs"]}
        for name, report in reports.items()
    }
    required_ppo_metrics = (
        "rollout.add", "rollout.gae", "ppo.update_total",
        "ppo.compute_loss", "optimizer.step",
    )
    for revision, report in reports.items():
        for run in report["runs"]:
            missing = [
                metric for metric in required_ppo_metrics
                if run.get("timings", {}).get(metric, {}).get("calls", 0) <= 0
            ]
            if missing:
                raise ValueError(
                    f"{revision} profile did not execute the full PPO path for "
                    f"{run['lobbies']} lobby/lobbies: {', '.join(missing)}"
                )
    for run in reports["590"]["runs"]:
        missing = [
            metric for metric in (
                "native.ppo_input.batch", "native.ppo_input.adapt",
                "actions.prepare_native_batch",
            )
            if run.get("timings", {}).get(metric, {}).get("calls", 0) <= 0
        ]
        if missing:
            raise ValueError(
                f"590 profile did not use the direct native PPO path for "
                f"{run['lobbies']} lobby/lobbies: {', '.join(missing)}"
            )
        if run.get("native_transport_buffer_count", 0) <= 0:
            raise ValueError("590 profile did not report native transport buffers.")
        if run.get("rollout_tensor_bytes_copied", 0) <= 0:
            raise ValueError("590 profile did not report RolloutBuffer copy volume.")
    lobby_counts = sorted(set.intersection(*(set(rows) for rows in by_revision.values())))
    if lobby_counts != sorted(configs[0]["lobby_counts"]):
        raise ValueError("One or more profile reports are missing a requested lobby count.")

    rows = []
    regressions = []
    for lobbies in lobby_counts:
        baseline = by_revision["573-1"][lobbies]
        previous = by_revision["589"][lobbies]
        current = by_revision["590"][lobbies]
        for key, label, direction in PRIMARY_METRICS:
            value_baseline = baseline.get(key)
            value_previous = previous.get(key)
            value_current = current.get(key)
            delta_previous = pct_change(value_current, value_previous)
            delta_baseline = pct_change(value_current, value_baseline)
            rows.append({
                "lobbies": lobbies,
                "metric": label,
                "baseline_573_1": value_baseline,
                "previous_589": value_previous,
                "current_590": value_current,
                "delta_vs_589_percent": delta_previous,
                "delta_vs_573_1_percent": delta_baseline,
                "direction": direction,
            })
            if key in {"training_wall_ms", "mean_step_ms"}:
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
                values = {
                    name: by_revision[name][lobbies].get("timings", {}).get(timing, {}).get(percentile)
                    for name in ("573-1", "589", "590")
                }
                if any(value is not None for value in values.values()):
                    rows.append({
                        "lobbies": lobbies,
                        "metric": f"{timing} {percentile.removesuffix('_ms')}",
                        "baseline_573_1": values["573-1"],
                        "previous_589": values["589"],
                        "current_590": values["590"],
                        "delta_vs_589_percent": pct_change(values["590"], values["589"]),
                        "delta_vs_573_1_percent": pct_change(values["590"], values["573-1"]),
                        "direction": "lower",
                    })

    args.output.mkdir(parents=True, exist_ok=True)
    summary = {
        "schema_version": 1,
        "benchmark": "tft.native-ppo-cutover.comparison",
        "revisions": {name: report.get("revision") for name, report in reports.items()},
        "configuration": configs[0],
        "max_regression_percent": args.max_regression_percent,
        "rows": rows,
        "regressions_over_threshold": regressions,
    }
    (args.output / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    markdown = [
        "# Native PPO final benchmark",
        "",
        f"- 573-1 baseline: `{summary['revisions']['573-1']}`",
        f"- Immediately previous #589: `{summary['revisions']['589']}`",
        f"- Final #590: `{summary['revisions']['590']}`",
        f"- Configuration: seed={configs[0]['seed']}, updates={configs[0]['updates']}, "
        f"rollout_steps={configs[0]['rollout_steps']}, batch_size={configs[0]['batch_size']}, "
        f"ppo_epochs={configs[0]['ppo_epochs']}, lobbies={configs[0]['lobby_counts']}",
        "",
        "Only the final result is compared against the immediately previous stage and the 573-1 baseline.",
        "",
    ]
    for lobbies in lobby_counts:
        markdown.extend([
            f"## {lobbies} lobby/lobbies",
            "",
            "| Metric | 573-1 | #589 | #590 | Δ vs #589 | Δ vs 573-1 |",
            "|---|---:|---:|---:|---:|---:|",
        ])
        for row in rows:
            if row["lobbies"] != lobbies:
                continue
            markdown.append(
                f"| {row['metric']} | {fmt(row['baseline_573_1'])} | "
                f"{fmt(row['previous_589'])} | {fmt(row['current_590'])} | "
                f"{fmt_pct(row['delta_vs_589_percent'])} | "
                f"{fmt_pct(row['delta_vs_573_1_percent'])} |"
            )
        markdown.append("")

    markdown.extend([
        "## Regression gate",
        "",
        f"Allowed measurement tolerance: {args.max_regression_percent:.1f}% for training wall and mean step time.",
    ])
    if regressions:
        markdown.append("")
        markdown.append("**Regressions above tolerance:**")
        for item in regressions:
            markdown.append(
                f"- {item['lobbies']} lobby/lobbies, {item['metric']} vs "
                f"{item['reference']}: +{item['regression_percent']:.1f}%"
            )
    else:
        markdown.extend(["", "No training wall/step-time regression exceeded the configured tolerance."])
    (args.output / "summary.md").write_text("\n".join(markdown) + "\n", encoding="utf-8")

    print(json.dumps({
        "summary": str(args.output / "summary.json"),
        "markdown": str(args.output / "summary.md"),
        "regressions_over_threshold": regressions,
    }, indent=2))
    return 1 if regressions else 0


if __name__ == "__main__":
    raise SystemExit(main())
