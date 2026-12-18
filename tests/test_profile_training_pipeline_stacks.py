from types import SimpleNamespace

from scripts.profile_training_pipeline import summarize_profiler_stacks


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
