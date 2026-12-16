import json

from viewer.longitudinal_audit import (
    build_longitudinal_audit,
    compatibility_identity,
    format_longitudinal_markdown,
    load_sessions,
)


def manifest(seed=1, feature="semantic-v9", learning_rate=0.0003):
    return {
        "algorithm": "PPO",
        "seed": seed,
        "policy": {"architecture_id": "native-ppo", "architecture_version": 3,
                   "action_dimensions": [9, 5, 9]},
        "contracts": {
            "semantic_state": {"contract": {"contract_id": feature}},
            "reward": {"contract_id": "reward-v9"},
            "action_mask": {"mask_contract": {"id": "mask-v1"}},
        },
        "engine": {"module": "tft_engine"},
        "catalogs": [{"catalog_id": "items", "sha256": "items-a"}],
        "training_config": {"learning_rate": learning_rate, "seed": seed,
                            "checkpoint_path": "checkpoint.pt", "total_updates": 100},
    }


def session(index, *, seed=1, placement=4, feature="semantic-v9", date=None):
    run_manifest = manifest(seed, feature)
    compatibility = compatibility_identity(run_manifest)
    return {
        "session_id": f"match-{index}", "run_id": f"run-{seed}",
        "created_at": date or f"2026-12-{index:02d}",
        "compatibility": compatibility, "seed": seed,
        "metrics": {
            "placement": placement, "survival_round": 6,
            "board_strength": 10, "ending_gold": 20,
            "purchases": 8, "pair_count": 2,
            "reward_total": 1.5, "evaluator_match_rate": 0.6,
        },
        "decision_quality": {
            "decision_count": 10, "strategy_transitions": 2,
            "strategy_distribution": {"counts": {"STABILIZE_BOARD": 5, "ACCUMULATE_RESOURCES": 5}},
            "action_distribution": {"counts": {"BUY": 7, "BUY_XP": 3}},
            "context_distribution": {"counts": {"low_hp": 4, "high_hp": 6}},
            "evaluator_matched": 6, "evaluator_eligible": 10,
        },
    }


def test_compatible_seeds_pool_but_seed_is_not_part_of_experiment_identity():
    first = compatibility_identity(manifest(seed=1))
    second = compatibility_identity(manifest(seed=2))
    assert first["fingerprint"] == second["fingerprint"]


def test_feature_or_training_config_changes_split_compatibility_groups():
    baseline = compatibility_identity(manifest(feature="semantic-v9"))
    changed_feature = compatibility_identity(manifest(feature="semantic-v10"))
    changed_lr = compatibility_identity(manifest(learning_rate=0.001))
    assert baseline["fingerprint"] != changed_feature["fingerprint"]
    assert baseline["fingerprint"] != changed_lr["fingerprint"]


def test_missing_compatibility_identity_is_excluded_not_pooled():
    incomplete = compatibility_identity({"algorithm": "PPO"})
    assert incomplete["missing_fields"]
    report = build_longitudinal_audit([{
        **session(1), "compatibility": incomplete,
    }])
    assert report["excluded_session_count"] == 1
    assert report["compatible_group_count"] == 0


def test_outcomes_and_ex_ante_decision_quality_are_separate():
    report = build_longitudinal_audit([session(1), session(2, seed=2)])
    group = report["groups"][0]["aggregate"]
    assert group["metrics"]["placement"]["n"] == 2
    assert group["evaluator_match_rate"]["n"] == 20
    assert group["decision_count"] == 20
    assert "decision_quality" in report["groups"][0]["sessions"][0]


def test_mean_uncertainty_and_rate_uncertainty_include_sample_size():
    report = build_longitudinal_audit([session(1), session(2, seed=2)])
    aggregate = report["groups"][0]["aggregate"]
    placement = aggregate["metrics"]["placement"]
    assert placement["n"] == 2
    assert placement["ci95_low"] is not None
    assert aggregate["evaluator_match_rate"]["n"] == 20
    assert aggregate["evaluator_match_rate"]["ci95_high"] is not None


def test_regression_candidate_requires_enough_samples_and_is_direction_aware():
    sessions = [
        session(1, placement=2, date="2026-12-01"),
        session(2, placement=2, date="2026-12-02"),
        session(3, placement=2, date="2026-12-03"),
        session(4, placement=6, date="2026-12-04"),
        session(5, placement=6, date="2026-12-05"),
        session(6, placement=6, date="2026-12-06"),
    ]
    report = build_longitudinal_audit(sessions)
    findings = report["groups"][0]["regressions"]
    placement = next(item for item in findings if item["metric"] == "placement")
    assert placement["classification"] == "regression_candidate"
    assert placement["baseline_n"] == 3
    assert placement["recent_n"] == 3


def test_report_labels_evaluator_as_comparison_not_training_target():
    report = build_longitudinal_audit([session(1)])
    markdown = format_longitudinal_markdown(report)
    assert "n | Média | IC 95%" in markdown
    assert "nunca supervisão do PPO" in markdown
    assert "não prova de causalidade" in markdown or "não conclusão causal" in markdown


def test_load_sessions_reads_run_manifest_and_behavior_report(tmp_path):
    run_dir = tmp_path / "run-a"
    run_dir.mkdir()
    (run_dir / "run_manifest.json").write_text(json.dumps(manifest()), encoding="utf-8")
    (run_dir / "behavioral_report.json").write_text(json.dumps({
        "session_metadata": {"match_id": "match-a", "termination_status": "completed",
                             "last_round_index": 7, "ending_gold": 15},
        "decision_timeline": [
            {"action_name": "BUY", "strategy": "STABILIZE_BOARD", "reward": 0.2},
            {"action_name": "BUY_XP", "strategy": "ACCUMULATE_RESOURCES", "reward": 0.1},
        ],
        "round_outcome_timeline": [{"placement": 3, "hp": 0, "board_strength": 12}],
        "action_evaluator_decision_metrics": {"matched_action_count": 1, "ppo_action_count": 2},
    }), encoding="utf-8")
    sessions, diagnostics = load_sessions(tmp_path)
    assert not diagnostics
    assert len(sessions) == 1
    assert sessions[0]["session_id"] == "match-a"
    assert sessions[0]["metrics"]["placement"] == 3
    assert sessions[0]["metrics"]["evaluator_match_rate"] == 0.5
    assert sessions[0]["decision_quality"]["decision_count"] == 2


def test_missing_summaries_are_reported_as_diagnostics(tmp_path):
    run_dir = tmp_path / "run-a"
    run_dir.mkdir()
    (run_dir / "run_manifest.json").write_text(json.dumps(manifest()), encoding="utf-8")
    sessions, diagnostics = load_sessions(tmp_path)
    assert not sessions
    assert diagnostics[0]["status"] == "missing_summary"
