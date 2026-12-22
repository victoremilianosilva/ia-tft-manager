from scripts.analyze_policy_distribution_collapse import analyze_records


def _decision(stage, round_number, probabilities, selected=0, mask=None):
    return {
        "stage": stage,
        "round": round_number,
        "policy_output": {
            "distributions": [{
                "head": "type",
                "logits": [4.0, -2.0],
                "mask": mask if mask is not None else [True, True],
                "probabilities": probabilities,
                "selected": selected,
            }]
        },
    }


def test_offline_report_flags_same_action_concentration_across_distinct_contexts():
    report = analyze_records([
        _decision("2", "1", [0.995, 0.005]),
        _decision("2", "2", [0.996, 0.004]),
    ])

    summary = report["heads"]["type"]
    assert summary["persistent_same_action_collapse"] is True
    assert summary["contexts_concentrated_99_percent"] == 2
    assert summary["selected_action_frequencies"] == {0: 2}
    assert summary["contexts"][0]["mean_entropy_nats"] > 0.0
    assert summary["contexts"][0]["mean_probability_margin"] == 0.99


def test_single_legal_action_is_not_misclassified_as_distribution_collapse():
    report = analyze_records([
        _decision("2", "1", [1.0, 0.0], mask=[True, False]),
        _decision("2", "2", [1.0, 0.0], mask=[True, False]),
    ])

    assert report["heads"] == {}


def test_high_probability_in_only_one_context_is_not_persistent_collapse():
    report = analyze_records([
        _decision("2", "1", [0.999, 0.001]),
        _decision("2", "2", [0.7, 0.3]),
    ])

    summary = report["heads"]["type"]
    assert summary["persistent_same_action_collapse"] is False
    assert summary["contexts_concentrated_99_percent"] == 1


def test_offline_report_rejects_invalid_probability_mass_and_mask_leakage():
    report = analyze_records([
        _decision("2", "1", [0.5, 0.5], mask=[True, False]),
        _decision("2", "2", [0.4, 0.4]),
    ])

    assert report["heads"] == {}
