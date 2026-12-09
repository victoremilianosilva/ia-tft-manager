import json
import sys

import pytest

from scripts import compare_native_ppo_profiles as compare
from scripts.profile_training_pipeline import NativeCallProxy, Profiler


def test_profiler_wrap_records_substage_without_changing_result():
    class Target:
        def calculate(self, value):
            return value * 2

    profiler = Profiler()
    profiler.wrap(Target, "calculate", "unit.substage")
    assert Target().calculate(21) == 42
    timing = profiler.report()["unit.substage"]
    assert timing["calls"] == 1
    assert timing["total_ms"] >= 0.0


def test_comparison_includes_new_hot_path_stages():
    expected = {
        "rollout.recurrent_batches",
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
    }
    assert expected.issubset(set(compare.TIMING_METRICS))


def test_profiler_functional_digest_is_stable_and_sensitive():
    first = Profiler()
    second = Profiler()
    changed = Profiler()
    first.digest_value("rewards", [0.0, 1.0, 2.0])
    second.digest_value("rewards", [0.0, 1.0, 2.0])
    changed.digest_value("rewards", [0.0, 1.0, 3.0])

    first_hash = first.functional_report()["rewards"]["sha256"]
    second_hash = second.functional_report()["rewards"]["sha256"]
    changed_hash = changed.functional_report()["rewards"]["sha256"]
    assert first_hash == second_hash
    assert first_hash != changed_hash


def _profile_report(revision, timing_offset=0.0):
    config = {
        "seed": 100,
        "seeds": [100, 101, 102],
        "repeats": 3,
        "updates": 2,
        "lobby_counts": [1, 2, 4],
        "players_per_lobby": 8,
        "rollout_steps": 32,
        "batch_size": 256,
        "ppo_epochs": 2,
        "device": "cpu",
        "ppo_enabled": True,
        "semantic_batch_enabled": True,
    }
    required_timings = (
        "rollout.add", "rollout.gae", "ppo.update_total",
        "ppo.compute_loss", "optimizer.step",
        "binding.step", "binding.step_array_autoreset", "wrapper.step", "vector.step_total",
        "native.ppo_input.batch", "native.ppo_input.adapt",
        "actions.prepare_native_batch", "policy.get_action",
    )
    functional_fields = (
        "actions", "logprobs", "rewards", "dones", "obs", "values", "masks",
        "advantages", "returns", "trajectory_valid", "optimization_valid",
        "semantic.numeric", "semantic.champion_ids", "semantic.trait_ids",
        "semantic.contract_hash", "native.decision_hashes", "native.next_hashes",
    )
    runs = []
    for repeat, seed in enumerate(config["seeds"]):
        for lobbies in config["lobby_counts"]:
            functional = {
                field: {"sha256": f"stable-{field}-{lobbies}-{seed}", "items": 1}
                for field in functional_fields
            }
            timings = {
                name: {
                    "calls": 1,
                    "median_ms": 1.0 + timing_offset,
                    "p95_ms": 1.2 + timing_offset,
                    "p99_ms": 1.3 + timing_offset,
                }
                for name in required_timings
            }
            runs.append({
                "repeat": repeat,
                "seed": seed,
                "lobbies": lobbies,
                "worker_count": lobbies,
                "lobby_execution": "native-worker-pool" if lobbies > 1 else "native-sequential",
                "effective_config": {
                    "learning_rate": 3e-4,
                    "num_lobbies": lobbies,
                    "seed": seed,
                    "device": "cpu",
                },
                "initial_policy_state_sha256": f"initial-{seed}",
                "final_policy_state_sha256": f"final-{lobbies}-{seed}",
                "functional_trace": functional,
                "timings": timings,
                "initialization_ms": 2.0 + timing_offset,
                "training_wall_ms": 100.0 + lobbies * 10 + repeat + timing_offset,
                "mean_step_ms": 10.0 + lobbies + repeat / 10 + timing_offset,
                "player_decisions_per_second": 1000.0 - lobbies * 10 - repeat,
                "process_cpu_ms": 80.0 + timing_offset,
                "rss_before_bytes": 100000,
                "rss_after_bytes": 110000 + int(timing_offset),
                "rss_delta_bytes": 10000 + int(timing_offset),
                "native_heap_used_before_bytes": 20000,
                "native_heap_used_after_bytes": 22000 + int(timing_offset),
                "native_heap_used_delta_bytes": 2000 + int(timing_offset),
                "python_tracemalloc_peak_bytes": 30000 + int(timing_offset),
                "python_live_traced_blocks": 200 + int(timing_offset),
                "rollout_tensor_bytes_copied": 4096,
                "native_transport_buffer_count": 3,
                "native_transport_buffer_bytes": 8192,
            })
    return {
        "schema_version": 2,
        "revision": revision,
        "configuration": config,
        "runs": runs,
    }


def _write_reports(tmp_path, *, reward_mismatch=False, missing_functional_field=None):
    paths = {}
    for name, offset in (("baseline", 0.0), ("previous", 0.0), ("current", 0.05)):
        report = _profile_report(name, offset)
        if reward_mismatch and name == "current":
            report["runs"][0]["functional_trace"]["rewards"]["sha256"] = "different-reward-trace"
        if missing_functional_field is not None:
            for run in report["runs"]:
                run["functional_trace"].pop(missing_functional_field, None)
        path = tmp_path / f"{name}.json"
        path.write_text(json.dumps(report), encoding="utf-8")
        paths[name] = path
    return paths


def test_compare_aggregates_repeats_and_reports_functional_parity(tmp_path, monkeypatch):
    paths = _write_reports(tmp_path)
    output = tmp_path / "comparison"
    monkeypatch.setattr(sys, "argv", [
        "compare_native_ppo_profiles",
        "--baseline", str(paths["baseline"]),
        "--previous", str(paths["previous"]),
        "--current", str(paths["current"]),
        "--output", str(output),
        "--max-regression-percent", "100",
    ])

    compare.main()

    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    wall = next(row for row in summary["rows"] if row["metric"] == "Training wall (ms)" and row["lobbies"] == 1)
    assert wall["current_590"]["count"] == 3
    assert wall["current_590"]["stdev"] > 0
    assert wall["delta_vs_589_percent"] > 0
    assert summary["repeat_count"] == 3
    assert summary["functional_mismatches"] == []
    assert all(row["status"] == "match" for row in summary["functional_parity"])


def test_compare_fails_and_preserves_report_on_reward_hash_mismatch(tmp_path, monkeypatch):
    paths = _write_reports(tmp_path, reward_mismatch=True)
    output = tmp_path / "comparison"
    monkeypatch.setattr(sys, "argv", [
        "compare_native_ppo_profiles",
        "--baseline", str(paths["baseline"]),
        "--previous", str(paths["previous"]),
        "--current", str(paths["current"]),
        "--output", str(output),
    ])

    with pytest.raises(SystemExit):
        compare.main()

    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    assert any(
        row["field"] == "rewards" and row["status"] == "mismatch"
        for row in summary["functional_mismatches"]
    )


@pytest.mark.parametrize("field", [
    "semantic.trait_ids",
    "semantic.contract_hash",
    "native.decision_hashes",
    "native.next_hashes",
])
def test_compare_fails_when_required_native_functional_hash_is_missing_everywhere(
    tmp_path, monkeypatch, field
):
    paths = _write_reports(tmp_path, missing_functional_field=field)
    output = tmp_path / "comparison"
    monkeypatch.setattr(sys, "argv", [
        "compare_native_ppo_profiles",
        "--baseline", str(paths["baseline"]),
        "--previous", str(paths["previous"]),
        "--current", str(paths["current"]),
        "--output", str(output),
    ])

    with pytest.raises(SystemExit, match="functional mismatch"):
        compare.main()

    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    assert any(
        row["field"] == field and row["status"] == "not_available"
        for row in summary["functional_mismatches"]
    )


def test_compare_marks_partially_missing_hash_as_not_comparable(tmp_path, monkeypatch):
    paths = _write_reports(tmp_path)
    current = json.loads(paths["current"].read_text(encoding="utf-8"))
    for run in current["runs"]:
        run["functional_trace"].pop("rewards", None)
    paths["current"].write_text(json.dumps(current), encoding="utf-8")
    output = tmp_path / "comparison"
    monkeypatch.setattr(sys, "argv", [
        "compare_native_ppo_profiles",
        "--baseline", str(paths["baseline"]),
        "--previous", str(paths["previous"]),
        "--current", str(paths["current"]),
        "--output", str(output),
    ])

    with pytest.raises(SystemExit, match="functional mismatch"):
        compare.main()

    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    assert any(
        row["field"] == "rewards" and row["status"] == "not_comparable"
        for row in summary["functional_mismatches"]
    )


def test_required_functional_fields_are_a_subset_of_reported_functional_fields():
    assert set(compare.REQUIRED_FUNCTIONAL_FIELDS) <= set(compare.FUNCTIONAL_FIELDS)


def test_native_call_proxy_requires_and_exports_real_batch_metrics():
    class NativeBatch:
        def __init__(self):
            self.enabled = False
            self.metrics = {
                "calls": 0, "total_nanoseconds": 0,
                "before_calls": 0, "before_nanoseconds": 0,
                "after_calls": 0, "after_nanoseconds": 0,
                "candidate_evaluations": 0, "trait_recalculations": 0,
                "lobbies": [
                    {"lobby_index": 0, "calls": 0, "total_nanoseconds": 0,
                     "before_calls": 0, "before_nanoseconds": 0,
                     "after_calls": 0, "after_nanoseconds": 0,
                     "candidate_evaluations": 0, "trait_recalculations": 0},
                    {"lobby_index": 1, "calls": 0, "total_nanoseconds": 0,
                     "before_calls": 0, "before_nanoseconds": 0,
                     "after_calls": 0, "after_nanoseconds": 0,
                     "candidate_evaluations": 0, "trait_recalculations": 0},
                ],
            }

        def set_strategic_profile_metrics_enabled(self, enabled):
            self.enabled = enabled

        def reset_strategic_profile_capture_metrics(self):
            pass

        def get_strategic_profile_capture_metrics(self):
            # pybind materializes a fresh dict/list snapshot on each call.
            return {
                **self.metrics,
                "lobbies": [dict(row) for row in self.metrics["lobbies"]],
            }

        def step_array_autoreset(self):
            self.metrics["calls"] += 2
            self.metrics["total_nanoseconds"] += 2000
            self.metrics["before_calls"] += 2
            self.metrics["before_nanoseconds"] += 1200
            self.metrics["candidate_evaluations"] += 7
            self.metrics["trait_recalculations"] += 2
            self.metrics["lobbies"][0]["calls"] += 1
            self.metrics["lobbies"][0]["total_nanoseconds"] += 700
            self.metrics["lobbies"][0]["before_calls"] += 1
            self.metrics["lobbies"][0]["before_nanoseconds"] += 700
            self.metrics["lobbies"][0]["candidate_evaluations"] += 3
            self.metrics["lobbies"][0]["trait_recalculations"] += 1
            self.metrics["lobbies"][1]["calls"] += 1
            self.metrics["lobbies"][1]["total_nanoseconds"] += 1300
            self.metrics["lobbies"][1]["before_calls"] += 1
            self.metrics["lobbies"][1]["before_nanoseconds"] += 500
            self.metrics["lobbies"][1]["candidate_evaluations"] += 4
            self.metrics["lobbies"][1]["trait_recalculations"] += 1
            return "step-result"

    profiler = Profiler()
    target = NativeBatch()
    proxy = NativeCallProxy(target, profiler)

    assert target.enabled is True
    assert proxy.step_array_autoreset() == "step-result"
    counters = profiler.counter_report()
    assert counters["native.strategic_profile.calls"] == 2
    assert counters["native.strategic_profile.candidate_evaluations"] == 7
    assert counters["native.strategic_profile.trait_recalculations"] == 2
    assert counters["native.strategic_profile.lobby_0.calls"] == 1
    assert counters["native.strategic_profile.lobby_1.calls"] == 1
    assert profiler.report()["native.strategic_profile.before"]["calls"] == 2


def test_native_call_proxy_fails_when_batch_metrics_are_not_bound():
    class UninstrumentedBatch:
        def step(self):
            return None

    with pytest.raises(RuntimeError, match="instrumentation is unavailable"):
        NativeCallProxy(UninstrumentedBatch(), Profiler())


def test_batch_manager_proxy_is_attached_to_vector_not_individual_engines():
    class BatchManager:
        def __init__(self):
            self.metrics = {
                "calls": 0, "total_nanoseconds": 0,
                "before_calls": 0, "before_nanoseconds": 0,
                "after_calls": 0, "after_nanoseconds": 0,
                "candidate_evaluations": 0, "trait_recalculations": 0,
                "lobbies": [{
                    "lobby_index": 0, "calls": 0, "total_nanoseconds": 0,
                    "before_calls": 0, "before_nanoseconds": 0,
                    "after_calls": 0, "after_nanoseconds": 0,
                    "candidate_evaluations": 0, "trait_recalculations": 0,
                }],
            }

        def set_strategic_profile_metrics_enabled(self, enabled):
            self.enabled = enabled

        def reset_strategic_profile_capture_metrics(self):
            pass

        def get_strategic_profile_capture_metrics(self):
            return {
                **self.metrics,
                "lobbies": [dict(row) for row in self.metrics["lobbies"]],
            }

    class IndividualEngine:
        pass

    class VectorEnv:
        def __init__(self):
            self._batch_manager = BatchManager()
            self.envs = [type("Wrapper", (), {"_engine": IndividualEngine()})()]

    from scripts.profile_training_pipeline import instrument_native_batch_manager

    vector_env = VectorEnv()
    individual_engine = vector_env.envs[0]._engine
    manager = vector_env._batch_manager
    proxy = instrument_native_batch_manager(vector_env, Profiler())

    assert proxy._target is manager
    assert vector_env._batch_manager is proxy
    assert vector_env.envs[0]._engine is individual_engine
    assert manager.enabled is True
