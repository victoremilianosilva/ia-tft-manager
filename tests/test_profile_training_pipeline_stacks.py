from types import SimpleNamespace

from scripts.profile_training_pipeline import summarize_profiler_stacks


def test_summarize_profiler_stacks_groups_operator_source_frames():
    events = [
        SimpleNamespace(
            name="aten::mm",
            stack=["policy.py:100", "trainer.py:200"],
            self_cpu_time_total=12.5,
        ),
        SimpleNamespace(
            name="aten::mm",
            stack=["policy.py:100", "trainer.py:200"],
            self_cpu_time_total=7.5,
        ),
        SimpleNamespace(
            name="aten::addmm",
            stack=["policy.py:300"],
            self_cpu_time_total=4.0,
        ),
        SimpleNamespace(
            name="aten::mm",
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
            name="aten::copy_",
            stack=[],
            self_cpu_time_total=3.0,
        )
    ]

    assert summarize_profiler_stacks(events, {"aten::copy_"}) == []
