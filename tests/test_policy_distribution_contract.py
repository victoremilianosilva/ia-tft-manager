"""Focused tests for action-mask legality and categorical sampling semantics."""

import pytest
import torch
from torch.distributions import Categorical

from policy import TFTPolicy


def test_masked_actions_have_exactly_zero_probability_and_valid_mass_sums_to_one():
    logits = torch.tensor([[100.0, 1.0, 3.0, -2.0]], dtype=torch.float32)
    mask = torch.tensor([[False, True, True, False]], dtype=torch.bool)

    masked = TFTPolicy._mask_logits(logits, mask)
    distribution = Categorical(logits=masked)

    assert torch.equal(distribution.probs[~mask], torch.zeros(2))
    assert distribution.probs[0, 1] > 0
    assert distribution.probs[0, 2] > 0
    assert distribution.probs.sum(dim=-1).item() == pytest.approx(1.0)


def test_single_legal_action_is_a_valid_degenerate_distribution():
    logits = torch.tensor([[3.0, -4.0, 100.0, 0.5]])
    mask = torch.tensor([[False, True, False, False]], dtype=torch.bool)

    masked = TFTPolicy._mask_logits(logits, mask)
    actions, distribution = TFTPolicy._sample_categorical(masked, deterministic=False)

    assert actions.tolist() == [1]
    assert distribution.probs.tolist() == [[0.0, 1.0, 0.0, 0.0]]
    assert distribution.entropy().item() == pytest.approx(0.0)


@pytest.mark.parametrize(
    "logits,mask,error,error_text",
    [
        (torch.zeros(1, 3), torch.zeros(1, 3, dtype=torch.bool), ValueError, "sem opções válidas"),
        (torch.zeros(1, 3), torch.ones(1, 3), TypeError, "torch.bool"),
        (torch.zeros(1, 3), torch.ones(1, 2, dtype=torch.bool), ValueError, "Shape de máscara"),
        (torch.tensor([[0.0, float("nan"), 1.0]]), torch.ones(1, 3, dtype=torch.bool), FloatingPointError, "NaN ou infinito"),
        (torch.tensor([[0.0, float("inf"), 1.0]]), torch.ones(1, 3, dtype=torch.bool), FloatingPointError, "NaN ou infinito"),
    ],
)
def test_invalid_masks_or_logits_fail_explicitly(logits, mask, error, error_text):
    with pytest.raises(error, match=error_text):
        TFTPolicy._mask_logits(logits, mask)


def test_argmax_and_sampling_both_respect_the_mask():
    logits = torch.tensor([[50.0, 2.0, 3.0, 40.0]])
    mask = torch.tensor([[False, True, True, False]], dtype=torch.bool)
    masked = TFTPolicy._mask_logits(logits, mask)

    deterministic, _ = TFTPolicy._sample_categorical(masked, deterministic=True)
    torch.manual_seed(20261222)
    sampled, _ = TFTPolicy._sample_categorical(masked.expand(512, -1), deterministic=False)

    assert deterministic.item() == 2
    assert set(sampled.tolist()).issubset({1, 2})


def test_categorical_sampling_is_seed_reproducible():
    logits = torch.tensor([[0.2, 1.0, -0.4], [2.0, 0.0, 0.5]])
    masked = TFTPolicy._mask_logits(logits, torch.ones_like(logits, dtype=torch.bool))

    torch.manual_seed(795)
    first, _ = TFTPolicy._sample_categorical(masked, deterministic=False)
    torch.manual_seed(795)
    second, _ = TFTPolicy._sample_categorical(masked, deterministic=False)

    assert torch.equal(first, second)


def test_sampling_frequency_tracks_the_masked_categorical_probabilities():
    logits = torch.tensor([[0.0, 1.0, 2.0, -1.0]])
    mask = torch.tensor([[True, True, False, True]], dtype=torch.bool)
    masked = TFTPolicy._mask_logits(logits, mask)
    distribution = Categorical(logits=masked)
    expected = distribution.probs[0]

    torch.manual_seed(20261222)
    samples = distribution.sample((6000,))
    observed = torch.bincount(samples[:, 0], minlength=4).float() / 6000.0

    assert torch.allclose(observed, expected, atol=0.025, rtol=0.0)
    assert observed[2].item() == 0.0


def test_deterministic_argmax_is_not_the_stochastic_sampling_contract():
    logits = torch.tensor([[0.0, 1.0, 2.0]])
    distribution = Categorical(logits=logits)

    deterministic, _ = TFTPolicy._sample_categorical(logits, deterministic=True)
    torch.manual_seed(17)
    stochastic, _ = TFTPolicy._sample_categorical(logits.expand(256, -1), deterministic=False)

    assert deterministic.item() == 2
    assert len(set(stochastic.tolist())) > 1
