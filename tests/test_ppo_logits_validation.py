import math

import pytest

from scripts.export_ppo_decision_logits import (
    _action_evidence,
    _validate_action_distribution,
    _validate_strategy_distribution,
)


def test_reconstructs_softmax_from_post_mask_logits_when_probabilities_missing():
    logits = [0.0, 1.0, 2.0, -100.0, -100.0, 0.0, -1.0]
    mask = [True, True, True, False, False, True, True]
    result = _validate_action_distribution(
        logits, mask, None, 2, None, True
    )

    legal_weights = [math.exp(value - 2.0) for value in (0.0, 1.0, 2.0, 0.0, -1.0)]
    denominator = sum(legal_weights)
    expected = [legal_weights[0] / denominator, legal_weights[1] / denominator,
                legal_weights[2] / denominator, 0.0, 0.0,
                legal_weights[3] / denominator, legal_weights[4] / denominator]
    assert result["status"] == "probabilities_reconstructed"
    assert result["probability_source"] == "reconstructed_from_masked_logits"
    assert result["probabilities"] == pytest.approx(expected)
    assert result["probability_sum"] == pytest.approx(1.0)
    assert result["selected_probability"] == pytest.approx(expected[2])
    assert result["entropy_nats"] == pytest.approx(
        -sum(p * math.log(p) for p in expected if p > 0)
    )


def test_validates_persisted_softmax_and_selected_probability():
    logits = [0.0, 1.0, 2.0, -100.0, -100.0, 0.0, -1.0]
    mask = [True, True, True, False, False, True, True]
    reconstructed = _validate_action_distribution(logits, mask, None, 2, None, True)
    result = _validate_action_distribution(
        logits, mask, reconstructed["probabilities"], 2,
        reconstructed["probabilities"][2], True,
    )
    assert result["status"] == "valid"
    assert result["errors"] == []
    assert result["softmax_max_abs_error"] == pytest.approx(0.0)


def test_rejects_nonzero_probability_for_masked_action_and_softmax_mismatch():
    logits = [0.0, 1.0, 2.0, -100.0, -100.0, 0.0, -1.0]
    mask = [True, True, True, False, False, True, True]
    probabilities = [0.1, 0.2, 0.3, 0.05, 0.0, 0.2, 0.15]
    result = _validate_action_distribution(logits, mask, probabilities, 2, 0.3, False)
    assert result["status"] == "invalid"
    assert "masked_action_probability_nonzero" in result["errors"]
    assert "persisted_probability_softmax_mismatch" in result["errors"]


def test_deterministic_selection_must_be_masked_argmax_but_stochastic_need_not():
    logits = [0.0, 1.0, 2.0, -100.0, -100.0, 0.0, -1.0]
    mask = [True, True, True, False, False, True, True]
    probabilities = _validate_action_distribution(logits, mask, None, 0, None, False)["probabilities"]
    deterministic = _validate_action_distribution(
        logits, mask, probabilities, 0, probabilities[0], True
    )
    stochastic = _validate_action_distribution(
        logits, mask, probabilities, 0, probabilities[0], False
    )
    assert "deterministic_selection_not_masked_argmax" in deterministic["errors"]
    assert "deterministic_selection_not_masked_argmax" not in stochastic["errors"]


def test_rejects_selected_masked_action_and_invalid_mask():
    logits = [0.0, 1.0, 2.0, -100.0, -100.0, 0.0, -1.0]
    mask = [True, True, True, False, False, True, True]
    selected_masked = _validate_action_distribution(
        logits, mask, None, 3, None, False
    )
    invalid_mask = _validate_action_distribution(
        logits, [True, False], None, 0, None, False
    )
    assert "selected_action_masked" in selected_masked["errors"]
    assert "action_mask_missing_or_invalid" in invalid_mask["errors"]
    assert invalid_mask["status"] == "incomplete"


def test_action_evidence_uses_reconstructed_probabilities_without_policy_reexecution():
    policy_output = {
        "action": [2, 0, 0, 0, 0, 0],
        "distributions": [{
            "head": "type",
            "logits": [0.0, 1.0, 2.0, -100.0, -100.0, 0.0, -1.0],
            "mask": [True, True, True, False, False, True, True],
        }],
    }
    result = _action_evidence(policy_output, {}, True)
    assert result["probability_validation"]["status"] == "probabilities_reconstructed"
    assert result["probability_validation"]["probability_source"] == "reconstructed_from_masked_logits"
    assert result["probabilities"][2] == pytest.approx(result["selected_probability"])



def test_strategy_head_softmax_is_validated_separately():
    logits = [0.0, -1.0, 2.0, 1.0, -2.0]
    mask = [True, True, True, True, False]
    weights = [math.exp(value - 2.0) for value in logits[:4]] + [0.0]
    total = sum(weights)
    probabilities = [value / total for value in weights]
    result = _validate_strategy_distribution(logits, mask, probabilities, 2)
    assert result["status"] == "valid"
    assert result["errors"] == []
    assert result["softmax_max_abs_error"] == pytest.approx(0.0)


def test_strategy_head_validation_rejects_masked_probability_and_wrong_selection():
    result = _validate_strategy_distribution(
        [0.0, -1.0, 2.0, 1.0, -2.0],
        [True, True, True, True, False],
        [0.05, 0.05, 0.7, 0.1, 0.1],
        4,
    )
    assert result["status"] == "invalid"
    assert "strategy_masked_probability_nonzero" in result["errors"]
    assert "strategy_selected_action_masked" in result["errors"]



def test_current_nine_action_contract_accepts_craft_and_reconstructs_masked_softmax():
    from scripts.export_ppo_decision_logits import ACTION_NAMES

    logits = [0.0, -1.0, -0.5, 0.2, -0.2, 0.1, -0.8, 4.0, 1.2]
    mask = [True, True, True, True, True, True, True, False, True]
    result = _validate_action_distribution(
        logits, mask, None, 8, None, True
    )

    assert len(ACTION_NAMES) == 9
    assert ACTION_NAMES[7] == "EQUIP_FROM_INVENTORY"
    assert ACTION_NAMES[8] == "CRAFT_AND_EQUIP"
    assert result["status"] == "probabilities_reconstructed"
    assert result["errors"] == []
    assert result["probabilities"][7] == 0.0
    assert result["selected_probability"] == pytest.approx(result["probabilities"][8])
    assert result["probability_sum"] == pytest.approx(1.0)


def test_action_evidence_marks_matching_nine_action_logits_and_mask_complete():
    policy_output = {
        "action": [8, 0, 0, 0, 0, 0],
        "action_name": "CRAFT_AND_EQUIP",
        "distributions": [{
            "head": "type",
            "logits": [0.0, -1.0, -0.5, 0.2, -0.2, 0.1, -0.8, -1.0e30, 1.2],
            "mask": [True, True, True, True, True, True, True, False, True],
            "selected_probability": None,
        }],
    }
    result = _action_evidence(policy_output, {}, True)

    assert result["evidence_status"] == "complete"
    assert result["probability_validation"]["status"] == "probabilities_reconstructed"
    assert result["selected_name"] == "CRAFT_AND_EQUIP"
    assert result["selected_id"] == 8



def test_export_filter_accepts_nine_action_masks_without_misclassifying_them():
    from scripts.export_ppo_decision_logits import _filter_reason

    mask = [True, False, False, True, False, True, True, False, True]
    assert _filter_reason(
        {"gold": 49, "hp": 50, "action": {"mask": mask}}, 50, 20
    ) == "excluded_below_gold_threshold_without_legal_economic_action"



def test_action_evidence_does_not_call_an_all_false_mask_complete():
    policy_output = {
        "action": [0, 0, 0, 0, 0, 0],
        "action_name": "BUY",
        "distributions": [{
            "head": "type",
            "logits": [0.0] * 9,
            "mask": [False] * 9,
        }],
    }
    result = _action_evidence(policy_output, {}, True)

    assert result["evidence_status"] == "partial"
    assert result["probability_validation"]["status"] == "incomplete"
