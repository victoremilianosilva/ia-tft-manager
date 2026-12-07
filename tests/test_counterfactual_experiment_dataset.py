from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
ANALYZER = REPOSITORY_ROOT / "scripts" / "analyze_counterfactual_valuation_reports.py"


def _write_dataset(root: Path, *, diverse: bool) -> None:
    root.mkdir(parents=True, exist_ok=True)
    assignments = []
    split_reports = {"train": [], "validation": [], "test": []}
    episode_id = 1
    for split in split_reports:
        for index in range(6):
            # Both fixtures must satisfy the stratified-round contract; the
            # negative fixture varies only non-temporal state dimensions.
            source_round = 3 + index
            fingerprint = f"source-{episode_id}"
            assignment = {
                "split": split,
                "episode_id": episode_id,
                "seed": 1000 + episode_id,
                "engine_instance_id": "engine-instance",
                "source_snapshot_sequence": episode_id,
                "source_player_decision_sequence": episode_id,
                "source_audit_fingerprint": fingerprint,
                "sampled_player_id": 0,
                "actual_source_round": source_round,
                "actual_source_stage": 1,
                "warmup_target_round": source_round,
                "warmup_decisions": 4,
            }
            assignments.append(assignment)
            split_reports[split].append({
                "contract_id": "tft.counterfactual-replay-report",
                "contract_version": 1,
                "engine_instance_id": "engine-instance",
                "episode_id": episode_id,
                "source_snapshot_sequence": episode_id,
                "player_id": 0,
                "source_player_decision_sequence": episode_id,
                "horizon_decisions": 8,
                "continuation_policy": "fixed_pass_forced_anvil",
                "source_round": source_round,
                "source_stage": 1,
                "source_audit_fingerprint": fingerprint,
                "source_metrics": {
                    "gold": 2 + index if diverse else 2,
                    "level": 2,
                    "hp": 100.0,
                    "highest_star": 1,
                    "owned_copy_equivalent": 1,
                    "board_unit_count": index if diverse else 0,
                    "bench_unit_count": 1,
                },
                "complete": True,
                "status": "complete_raw_evidence_only",
                "branches": [
                    {
                        "observed": True,
                        "status": "completed",
                        "handler_applied": True,
                        "horizon_reached": True,
                        "source_audit_fingerprint": fingerprint,
                    },
                    {
                        "observed": False,
                        "status": "completed",
                        "handler_applied": True,
                        "horizon_reached": True,
                        "source_audit_fingerprint": fingerprint,
                    },
                ],
                "evidence_deltas": [],
                "reward_activation_allowed": False,
                "scalar_opportunity_cost": None,
            })
            episode_id += 1

    manifest = {
        "contract_id": "tft.counterfactual-experiment-dataset.v2",
        "contract_version": 3,
        "sampling_design": {
            "kind": "stratified_target_round",
            "target_round_min": 3,
            "target_round_max": 8,
            "episodes_per_split_minimum": 6,
            "policy_scope": "seeded_native_legal_behavior_not_ppo",
        },
        "source_revision": "test-revision",
        "champion_catalog_fingerprint": "champions",
        "item_catalog_fingerprint": "items",
        "configuration_fingerprint": "config",
        "horizon_decisions": 8,
        "observed_policy": "seeded_native_legal_behavior_v1",
        "continuation_policy": "fixed_pass_forced_anvil",
        "episode_assignments": assignments,
    }
    (root / "manifest.json").write_text(
        json.dumps(manifest), encoding="utf-8"
    )
    for split, reports in split_reports.items():
        (root / f"{split}.json").write_text(
            json.dumps(reports), encoding="utf-8"
        )


def _run_analyzer(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ANALYZER), "--input-dir", str(root)],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_dataset_analyzer_accepts_diverse_native_source_states(tmp_path: Path) -> None:
    _write_dataset(tmp_path, diverse=True)

    result = _run_analyzer(tmp_path)

    assert result.returncode == 0, result.stderr
    summary = json.loads((tmp_path / "valuation_summary.json").read_text(encoding="utf-8"))
    assert summary["state_coverage"]["train"]["unique_non_temporal_state_profiles"] == 6
    assert summary["continuation_policy"] == "fixed_pass_forced_anvil"
    assert summary["dataset_manifest"]["policy_scope"] == (
        "seeded legal exploratory behavior; not PPO inference"
    )
    assert summary["reward_activation_allowed"] is False
    assert summary["coefficients_approved"] is False


def test_dataset_analyzer_rejects_repeated_source_state_profiles(tmp_path: Path) -> None:
    _write_dataset(tmp_path, diverse=False)

    result = _run_analyzer(tmp_path)

    assert result.returncode != 0
    assert "fewer than two distinct non-temporal source-state profiles" in result.stderr
