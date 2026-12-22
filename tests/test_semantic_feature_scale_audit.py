import torch
import pytest

from action_contract import ACTION_DIMS, MASK_SHAPES
from policy import TFTPolicy
from scripts.audit_semantic_feature_scales import (
    GLOBAL_FEATURE_NAMES, _feature_ranges, analyze_semantic_features, run_gradient_probe,
)
from semantic_observation import SEMANTIC_NUMERIC_DIM
from semantic_fixtures import semantic_item_views


def _semantic_batch(batch_size=4):
    numeric = torch.zeros((batch_size, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    numeric[:, 0] = torch.tensor([0.2, 0.4, 0.6, 0.8])[:batch_size]
    numeric[:, 5] = torch.tensor([0.2, 0.25, 0.5, 1.0])[:batch_size]
    numeric[:, 70] = 1.0
    numeric[:, 71] = 0.8
    return {
        "contract_id": "tft.ppo.semantic-native-state.v9",
        "numeric": numeric,
        "champion_ids": torch.ones((batch_size, 42), dtype=torch.long),
        "items": semantic_item_views(numeric),
    }


def test_semantic_feature_ranges_cover_v9_carrier_without_overlap():
    ranges = _feature_ranges()
    ordered = sorted((start, end, name) for name, (start, end, _) in ranges.items())
    assert ordered[0][0] == 0
    for previous, current in zip(ordered, ordered[1:]):
        assert previous[1] == current[0], (previous, current)
    assert ordered[-1][1] == SEMANTIC_NUMERIC_DIM
    assert len(GLOBAL_FEATURE_NAMES) == 72


def test_semantic_feature_audit_reports_known_distribution_and_constants():
    report = analyze_semantic_features(_semantic_batch()["numeric"])
    gold = report["global_features"][5]
    assert gold["name"] == "gold/200"
    assert gold["min"] == pytest.approx(0.2)
    assert gold["max"] == pytest.approx(1.0)
    assert gold["constant"] is False
    empty = report["groups"]["item_inventory"]["summary"]
    assert empty["constant"] is True
    assert empty["zero_fraction"] == 1.0
    assert empty["unit_interval_violation_count"] == 0


def test_semantic_feature_audit_surfaces_non_finite_and_item_range_violations():
    numeric = _semantic_batch()["numeric"]
    item_start = _feature_ranges()["item_components"][0]
    numeric[0, 0] = float("nan")
    numeric[1, item_start] = 1.5
    report = analyze_semantic_features(numeric)
    assert report["global_features"][0]["non_finite_count"] == 1
    assert report["groups"]["item_components"]["summary"]["unit_interval_violation_count"] == 1


def test_semantic_feature_audit_rejects_wrong_contract_shape():
    with pytest.raises(ValueError, match="semantic numeric batch"):
        analyze_semantic_features(torch.zeros((2, 12)))


def test_gradient_probe_measures_semantic_encoder_and_gru_without_optimizer_step(monkeypatch):
    monkeypatch.setenv("TFT_GRU_COMPILE", "0")
    monkeypatch.setenv("TFT_GRU_SEQUENCE_COMPILE", "0")
    torch.manual_seed(79901)
    batch_size = 4
    policy = TFTPolicy(
        obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32, semantic_vocab_size=64,
    )
    with torch.no_grad():
        policy.semantic_encoder[-1].weight.normal_(mean=0.0, std=0.01)
    semantic = _semantic_batch(batch_size)
    observations = torch.zeros((batch_size, 1), dtype=torch.float32)
    masks = {
        name: torch.ones((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    with torch.no_grad():
        sampled = policy.get_action(
            observations, masks=masks, deterministic=True, semantic_state=semantic
        )
    actions, old_logprobs = sampled[0], sampled[1]
    returns = sampled[3].reshape(batch_size) + 0.25
    advantages = torch.tensor([0.5, -0.5, 1.0, -1.0])
    before = {name: parameter.detach().clone() for name, parameter in policy.named_parameters()}
    report = run_gradient_probe(
        policy, observations, masks, semantic, actions, old_logprobs.detach(),
        advantages, returns.detach(),
    )
    assert report["batch_size"] == batch_size
    assert report["optimizer_step_performed"] is False
    assert report["weights_updated"] is False
    assert report["parameter_gradient_groups"]["semantic_encoder"]["l2"] > 0.0
    assert report["parameter_gradient_groups"]["gru"]["l2"] > 0.0
    assert report["activation_magnitude_groups"]["fusion_latent"]["finite_count"] > 0
    assert report["activation_magnitude_groups"]["recurrent_output"]["finite_count"] > 0
    assert report["semantic_encoder_input_gradient_groups"]["global_economy_and_progression"]["present"]
    for name, parameter in policy.named_parameters():
        torch.testing.assert_close(parameter, before[name])


def test_global_contract_preserves_above_one_and_negative_scores_without_clipping():
    numeric = _semantic_batch()["numeric"]
    numeric[:, 5] = 1.25
    numeric[:, 56] = -0.25
    report = analyze_semantic_features(numeric)
    global_stats = report["groups"]["global"]["summary"]
    assert global_stats["max"] == pytest.approx(1.25)
    assert global_stats["min"] == pytest.approx(-0.25)
    assert global_stats["unit_interval_violation_count"] is None
    assert report["global_features"][56]["min"] == pytest.approx(-0.25)


def test_semantic_feature_audit_rejects_dtype_coercion():
    with pytest.raises(TypeError, match="float32"):
        analyze_semantic_features(torch.zeros((2, SEMANTIC_NUMERIC_DIM), dtype=torch.float64))
