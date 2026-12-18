from types import SimpleNamespace

import torch

from scripts.profile_training_pipeline import (
    Profiler,
    recurrent_sequence_compile_report,
    summarize_profiler_stacks,
)


def test_summarize_profiler_stacks_uses_grouped_operator_events():
    events = [
        SimpleNamespace(
            key="aten::mm",
            count=2,
            stack=["policy.py:100", "trainer.py:200"],
            self_cpu_time_total=20.0,
        ),
        SimpleNamespace(
            key="aten::addmm",
            count=1,
            stack=["policy.py:300"],
            self_cpu_time_total=4.0,
        ),
        SimpleNamespace(
            key="aten::mm",
            count=1,
            stack=["unrelated.py:1"],
            self_cpu_time_total=100.0,
        ),
    ]

    rows = summarize_profiler_stacks(events, {"aten::mm", "aten::addmm"})

    assert rows == [
        {
            "operator": "aten::mm",
            "calls": 2,
            "self_cpu_time_us": 20.0,
            "stack": ["policy.py:100", "trainer.py:200"],
        },
        {
            "operator": "aten::addmm",
            "calls": 1,
            "self_cpu_time_us": 4.0,
            "stack": ["policy.py:300"],
        },
    ]


def test_summarize_profiler_stacks_ignores_events_without_stack():
    events = [
        SimpleNamespace(
            key="aten::copy_",
            count=3,
            stack=[],
            self_cpu_time_total=3.0,
        )
    ]

    assert summarize_profiler_stacks(events, {"aten::copy_"}) == []



def test_summarize_profiler_stacks_keeps_deeper_module_context():
    stack = [f"frame_{index}" for index in range(12)]
    events = [
        SimpleNamespace(
            key="aten::mm",
            count=1,
            stack=stack,
            self_cpu_time_total=1.0,
        )
    ]

    rows = summarize_profiler_stacks(events, {"aten::mm"})

    assert len(rows) == 1
    assert rows[0]["stack"] == stack


def test_summarize_profiler_stacks_can_retain_all_selected_operator_groups():
    events = [
        SimpleNamespace(
            key=f"aten::op_{index}",
            count=1,
            stack=[f"policy.py:{index}"],
            self_cpu_time_total=float(20 - index),
        )
        for index in range(12)
    ]

    rows = summarize_profiler_stacks(
        events,
        {f"aten::op_{index}" for index in range(12)},
        limit=40,
    )

    assert len(rows) == 12
    assert rows[0]["operator"] == "aten::op_0"
    assert rows[-1]["operator"] == "aten::op_11"



def test_copy_operator_stacks_are_not_lost_behind_global_top_n():
    events = [
        SimpleNamespace(
            key=f"aten::op_{index}",
            count=1,
            stack=[f"other.py:{index}"],
            self_cpu_time_total=float(100 - index),
        )
        for index in range(60)
    ]
    events.append(
        SimpleNamespace(
            key="aten::copy_",
            count=400,
            stack=["policy.py:1415", "policy.py:2361"],
            self_cpu_time_total=1.8,
        )
    )

    rows = summarize_profiler_stacks(events, {"aten::copy_"}, limit=50)

    assert rows == [
        {
            "operator": "aten::copy_",
            "calls": 400,
            "self_cpu_time_us": 1.8,
            "stack": ["policy.py:1415", "policy.py:2361"],
        }
    ]


def test_composition_candidate_flow_report_tracks_each_pipeline_stage():
    profiler = Profiler()
    profiler.composition_candidate_input_samples = [
        (8, 2, 2, 5, (2, 3), torch.tensor(3)),
        (8, 1, 1, 1, (1,), torch.tensor(1)),
    ]
    profiler.strategy_decision_row_samples = [4, 2]
    profiler.composition_sampler_samples = [
        (3, torch.tensor(5), 96, 32),
    ]

    report = profiler.composition_candidate_flow_report()

    assert report == {
        "projection_batches": 2,
        "player_rows": 16,
        "sidecar_sets_present": 3,
        "sidecar_sets_valid": 3,
        "candidate_options_total": 6,
        "candidate_option_count_distribution": {
            "options_1": 1,
            "options_2": 1,
            "options_3": 1,
        },
        "semantic_mask_rows_with_candidates": 4,
        "strategy_decision_batches": 2,
        "strategy_decision_rows": 6,
        "composition_decision_batches": 1,
        "composition_decision_rows": 3,
        "composition_sampler_candidate_slots": 96,
        "composition_sampler_legal_candidates": 5,
    }


def test_composition_candidate_flow_report_handles_no_observed_candidates():
    report = Profiler().composition_candidate_flow_report()

    assert report["projection_batches"] == 0
    assert report["sidecar_sets_present"] == 0
    assert report["semantic_mask_rows_with_candidates"] == 0
    assert report["strategy_decision_rows"] == 0
    assert report["composition_decision_rows"] == 0



def test_recurrent_sequence_compile_report_distinguishes_disabled_eager():
    policy = SimpleNamespace(
        recurrent_sequence_compile_enabled=False,
        _recurrent_sequence_compile_failed=False,
        _compiled_recurrent_sequence=None,
    )
    assert recurrent_sequence_compile_report(policy)["effective_path"] == "eager_disabled"


def test_recurrent_sequence_compile_report_distinguishes_compiled_path():
    policy = SimpleNamespace(
        recurrent_sequence_compile_enabled=True,
        _recurrent_sequence_compile_failed=False,
        _compiled_recurrent_sequence=object(),
    )
    report = recurrent_sequence_compile_report(policy)
    assert report == {
        "requested": True,
        "compile_failed": False,
        "compiled_callable_initialized": True,
        "effective_path": "compiled",
    }


def test_recurrent_sequence_compile_report_records_eager_fallback():
    policy = SimpleNamespace(
        recurrent_sequence_compile_enabled=True,
        _recurrent_sequence_compile_failed=True,
        _compiled_recurrent_sequence=None,
    )
    assert recurrent_sequence_compile_report(policy)["effective_path"] == "eager_fallback"


def test_recurrent_sequence_compile_report_marks_unexercised_request():
    policy = SimpleNamespace(
        recurrent_sequence_compile_enabled=True,
        _recurrent_sequence_compile_failed=False,
        _compiled_recurrent_sequence=None,
    )
    assert recurrent_sequence_compile_report(policy)["effective_path"] == "requested_not_exercised"
