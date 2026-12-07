#!/usr/bin/env python3
"""Validate and summarize native counterfactual replay artifacts."""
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", required=True, type=Path)
    args = parser.parse_args()

    root = args.input_dir
    manifest = load_json(root / "manifest.json")
    if manifest.get("contract_id") != "tft.counterfactual-experiment-dataset.v1":
        raise ValueError("Unsupported experiment dataset manifest.")
    assignments = manifest.get("episode_assignments")
    if not isinstance(assignments, list) or not assignments:
        raise ValueError("Experiment manifest has no episode assignments.")

    assigned = {}
    seeds = set()
    for row in assignments:
        split = row.get("split")
        episode = row.get("episode_id")
        seed = row.get("seed")
        if split not in ("train", "validation", "test"):
            raise ValueError("Unknown dataset split in manifest.")
        if not isinstance(episode, int) or episode <= 0:
            raise ValueError("Invalid episode identity in manifest.")
        if not isinstance(seed, int) or seed in seeds:
            raise ValueError("Missing or duplicated deterministic seed.")
        seeds.add(seed)
        if episode in assigned:
            raise ValueError("Episode identity is duplicated across dataset assignments.")
        assigned[episode] = split

    reports_by_split = {}
    for split in ("train", "validation", "test"):
        reports = load_json(root / f"{split}.json")
        if not isinstance(reports, list) or not reports:
            raise ValueError(f"Split {split} has no replay reports.")
        for report in reports:
            episode = report.get("episode_id")
            if assigned.get(episode) != split:
                raise ValueError(f"Report episode {episode} does not match manifest split {split}.")
        reports_by_split[split] = reports

    result = analyze_counterfactual_valuation_reports(reports_by_split=reports_by_split)
    result["dataset_manifest"] = {
        "source_revision": manifest["source_revision"],
        "champion_catalog_fingerprint": manifest["champion_catalog_fingerprint"],
        "item_catalog_fingerprint": manifest["item_catalog_fingerprint"],
        "configuration_fingerprint": manifest["configuration_fingerprint"],
        "horizon_decisions": manifest["horizon_decisions"],
        "episode_assignments": len(assignments),
        "unique_seeds": len(seeds),
    }
    result["reward_activation_allowed"] = False
    result["coefficients_approved"] = False
    result["coefficients_fitted"] = False
    result["scalar_opportunity_cost"] = None

    output = root / "valuation_summary.json"
    with output.open("w", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")
    print(f"Validated native reports; summary: {output}")
    print(json.dumps(result["episode_counts"], sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
