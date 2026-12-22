#!/usr/bin/env python3
"""Validate native counterfactual replay artifacts and source-state coverage."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Executing this file by path places scripts/ (not the repository root) on sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from reward_signal_calibration import analyze_counterfactual_valuation_reports


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def _integer(value, name: str, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"Invalid {name} in native experiment dataset.")
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", required=True, type=Path)
    args = parser.parse_args()

    root = args.input_dir
    manifest = load_json(root / "manifest.json")
    if (manifest.get("contract_id") != "tft.counterfactual-experiment-dataset.v2" or
            manifest.get("contract_version") != 3):
        raise ValueError("Unsupported experiment dataset manifest.")
    if manifest.get("observed_policy") != "seeded_native_legal_behavior_v1":
        raise ValueError("Dataset must declare its exact observed behavior policy.")
    sampling = manifest.get("sampling_design")
    if (not isinstance(sampling, dict) or sampling.get("kind") != "stratified_target_round"
            or sampling.get("target_round_min") != 3 or sampling.get("target_round_max") != 8
            or sampling.get("episodes_per_split_minimum") != 6
            or sampling.get("policy_scope") != "seeded_native_legal_behavior_not_ppo"):
        raise ValueError("Dataset sampling design is missing or unsupported.")
    assignments = manifest.get("episode_assignments")
    if not isinstance(assignments, list) or not assignments:
        raise ValueError("Experiment manifest has no episode assignments.")

    assigned = {}
    seeds = set()
    for row in assignments:
        split = row.get("split")
        episode = _integer(row.get("episode_id"), "episode_id", 1)
        seed = _integer(row.get("seed"), "seed", 0)
        if split not in ("train", "validation", "test"):
            raise ValueError("Unknown dataset split in manifest.")
        if seed in seeds:
            raise ValueError("Missing or duplicated deterministic seed.")
        seeds.add(seed)
        if episode in assigned:
            raise ValueError("Episode identity is duplicated across dataset assignments.")
        for field in ("engine_instance_id", "source_audit_fingerprint"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f"Manifest assignment is missing {field}.")
        assigned[episode] = row

    reports_by_split = {}
    state_coverage = {}
    for split in ("train", "validation", "test"):
        reports = load_json(root / f"{split}.json")
        if not isinstance(reports, list) or len(reports) < 6:
            raise ValueError(f"Split {split} has no replay reports.")

        profiles = set()
        rounds, stages, levels, gold_values = set(), set(), [], []
        board_counts, bench_counts = [], []
        for report in reports:
            episode = _integer(report.get("episode_id"), "report episode_id", 1)
            assignment = assigned.get(episode)
            if assignment is None or assignment.get("split") != split:
                raise ValueError(f"Report episode {episode} does not match manifest split {split}.")
            identity_pairs = (
                ("engine_instance_id", "engine_instance_id"),
                ("source_audit_fingerprint", "source_audit_fingerprint"),
                ("source_player_decision_sequence", "source_player_decision_sequence"),
                ("source_snapshot_sequence", "source_snapshot_sequence"),
                ("player_id", "sampled_player_id"),
                ("source_round", "actual_source_round"),
                ("source_stage", "actual_source_stage"),
            )
            for report_key, manifest_key in identity_pairs:
                if report.get(report_key) != assignment.get(manifest_key):
                    raise ValueError(
                        f"Episode {episode} report/manifest identity mismatch: {report_key}."
                    )
            if report.get("continuation_policy") != manifest.get("continuation_policy"):
                raise ValueError(f"Episode {episode} continuation policy differs from the manifest.")

            metrics = report.get("source_metrics")
            if not isinstance(metrics, dict):
                raise ValueError(f"Episode {episode} has no source metrics.")
            source_round = _integer(report.get("source_round"), "source_round", 1)
            source_stage = _integer(report.get("source_stage"), "source_stage", 1)
            level = _integer(metrics.get("level"), "source level", 1)
            gold = _integer(metrics.get("gold"), "source gold", 0)
            board_count = _integer(metrics.get("board_unit_count"), "board unit count", 0)
            bench_count = _integer(metrics.get("bench_unit_count"), "bench unit count", 0)
            highest_star = _integer(metrics.get("highest_star"), "highest star", 0)
            owned_copies = _integer(metrics.get("owned_copy_equivalent"), "owned copies", 0)
            hp = metrics.get("hp")
            if isinstance(hp, bool) or not isinstance(hp, (int, float)):
                raise ValueError(f"Episode {episode} has invalid source HP.")

            # The profile intentionally excludes sequence/fingerprint identity:
            # identical game states must not count as diverse just because they
            # were captured at different timestamps.
            # Temporal variety alone is not enough: require variation in
            # the economic/board/unit state, not merely a later timestamp.
            profiles.add((
                level, gold, round(float(hp), 3), board_count, bench_count,
                highest_star, owned_copies,
            ))
            rounds.add(source_round)
            stages.add(source_stage)
            levels.append(level)
            gold_values.append(gold)
            board_counts.append(board_count)
            bench_counts.append(bench_count)

        if not set(range(3, 9)).issubset(rounds):
            raise ValueError(f"Split {split} does not cover every stratified target round 3-8.")
        if len(profiles) < 2:
            raise ValueError(
                f"Split {split} contains fewer than two distinct non-temporal source-state profiles; "
                "increase episodes or vary native rollout seeds."
            )
        state_coverage[split] = {
            "episode_count": len(reports),
            "unique_non_temporal_state_profiles": len(profiles),
            "source_rounds": sorted(rounds),
            "source_stages": sorted(stages),
            "level_range": [min(levels), max(levels)],
            "gold_range": [min(gold_values), max(gold_values)],
            "board_unit_count_range": [min(board_counts), max(board_counts)],
            "bench_unit_count_range": [min(bench_counts), max(bench_counts)],
            "status": "diverse_source_states",
        }
        reports_by_split[split] = reports

    if len(assigned) != sum(len(rows) for rows in reports_by_split.values()):
        raise ValueError("Manifest/report episode assignment counts do not match.")

    result = analyze_counterfactual_valuation_reports(reports_by_split=reports_by_split)
    result["state_coverage"] = state_coverage
    result["dataset_manifest"] = {
        "contract_id": manifest["contract_id"],
        "source_revision": manifest["source_revision"],
        "champion_catalog_fingerprint": manifest["champion_catalog_fingerprint"],
        "item_catalog_fingerprint": manifest["item_catalog_fingerprint"],
        "configuration_fingerprint": manifest["configuration_fingerprint"],
        "horizon_decisions": manifest["horizon_decisions"],
        "observed_policy": manifest["observed_policy"],
        "continuation_policy": manifest["continuation_policy"],
        "episode_assignments": len(assignments),
        "unique_seeds": len(seeds),
        "policy_scope": "seeded legal exploratory behavior; not PPO inference",
        "sampling_design": sampling,
    }
    # This dataset is evidence collection only. Neither the analyzer nor this
    # manifest can approve coefficients or activate the PPO reward.
    result["reward_activation_allowed"] = False
    result["coefficients_approved"] = False
    result["coefficients_fitted"] = False
    result["scalar_opportunity_cost"] = None

    output = root / "valuation_summary.json"
    with output.open("w", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")
    print(f"Validated native reports and source-state coverage; summary: {output}")
    print(json.dumps({
        "episode_counts": result["episode_counts"],
        "state_coverage": state_coverage,
        "reward_activation_allowed": False,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
