import pytest

from scripts.audit_policy_counterfactual import _compare, _intervene
from semantic_fixtures import semantic_policy_state


def _global_names():
    names = [f"feature_{index}" for index in range(72)]
    names[5] = "gold/200"
    names[10] = "gold_before_interest/200"
    names[11] = "interest_if_resolved_now/5"
    names[16] = "round/50"
    names[23] = "actions_taken_this_round/10"
    names[24] = "board_move_age[0:28]/10"
    names[54] = "board_quality_score"
    names[55] = "board_positional_score"
    return names


def test_economy_intervention_clones_numeric_and_rebuilds_item_views():
    state = semantic_policy_state(1)
    original = state["numeric"].clone()
    changed, features = _intervene(state, "economy_and_interest", _global_names())

    assert len(features) == 3
    assert state["numeric"].equal(original)
    assert changed["numeric"] is not state["numeric"]
    assert changed["items"]["components"].untyped_storage().data_ptr() == (
        changed["numeric"].untyped_storage().data_ptr()
    )
    assert all(item["before"] != item["after"] for item in features)


def test_counterfactual_comparison_reports_logits_probabilities_and_mask():
    before = {
        "pre_mask_logits": [0.0, 1.0, 2.0],
        "logits": [-1e30, 1.0, 2.0],
        "probabilities": [0.0, 0.2689414, 0.7310586],
        "entropy_nats": 0.5822,
        "mask": [False, True, True],
        "selected": 2,
    }
    after = {
        "pre_mask_logits": [0.0, 1.2, 1.8],
        "logits": [-1e30, 1.2, 1.8],
        "probabilities": [0.0, 0.3543437, 0.6456563],
        "entropy_nats": 0.6501,
        "mask": [False, True, True],
        "selected": 2,
    }

    result = _compare(before, after, [{"row": 0, "feature": "gold/200"}], 0,
                      "economy_and_interest", 3)

    assert result["mask_unchanged"] is True
    assert result["numerical_distribution_changed"] is True
    assert result["action_type_changed"] is False
    assert result["max_absolute_logit_delta"] == pytest.approx(0.2)
    assert result["max_absolute_probability_delta"] == pytest.approx(0.0854023)


def test_counterfactual_comparison_rejects_changed_action_masks():
    before = {
        "pre_mask_logits": [0.0, 1.0], "logits": [0.0, 1.0],
        "probabilities": [0.2, 0.8], "entropy_nats": 0.5,
        "mask": [True, True], "selected": 1,
    }
    after = dict(before, mask=[False, True])

    with pytest.raises(RuntimeError, match="masks changed"):
        _compare(before, after, [], 0, "economy_and_interest", 0)
