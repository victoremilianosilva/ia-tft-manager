import torch

import policy
from policy import TFTPolicy


def test_sampling_reuses_the_categorical_distribution_for_scoring(monkeypatch):
    real_categorical = policy.Categorical
    created = []

    def counting_categorical(*args, **kwargs):
        distribution = real_categorical(*args, **kwargs)
        created.append(distribution)
        return distribution

    monkeypatch.setattr(policy, "Categorical", counting_categorical)
    logits = torch.tensor([[0.25, 1.5, -0.5], [2.0, -1.0, 0.0]])

    actions, distribution = TFTPolicy._sample_categorical(
        logits, deterministic=False
    )

    assert len(created) == 1
    assert distribution is created[0]
    assert distribution.log_prob(actions).shape == (2,)
    assert distribution.entropy().shape == (2,)


def test_deterministic_sampling_still_returns_the_scoring_distribution():
    logits = torch.tensor([[0.25, 1.5, -0.5], [2.0, -1.0, 0.0]])

    actions, distribution = TFTPolicy._sample_categorical(
        logits, deterministic=True
    )

    assert torch.equal(actions, torch.tensor([1, 0]))
    assert torch.allclose(
        distribution.log_prob(actions),
        torch.distributions.Categorical(logits=logits).log_prob(actions),
    )



def test_semantic_item_views_reuse_numeric_finiteness_validation(monkeypatch):
    numeric = torch.zeros((2, policy.SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    semantic_state = {
        "contract_id": policy.SEMANTIC_STATE_CONTRACT_ID,
        "numeric": numeric,
        "items": {
            "components": numeric[:, :10].view(2, 10),
            "inventory": numeric[:, 10:20].view(2, 2, 5),
        },
    }
    calls = []
    real_isfinite = torch.isfinite

    def counting_isfinite(value):
        calls.append(value)
        return real_isfinite(value)

    monkeypatch.setattr(policy.torch, "isfinite", counting_isfinite)
    TFTPolicy._validate_semantic_state_finite(
        semantic_state, torch.zeros((2, 1), dtype=torch.float32)
    )

    assert len(calls) == 1
    assert calls[0] is numeric


def test_independent_semantic_item_tensors_keep_finiteness_validation():
    numeric = torch.zeros((2, policy.SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    independent_item = torch.tensor([[float("nan")], [0.0]], dtype=torch.float32)
    semantic_state = {
        "contract_id": policy.SEMANTIC_STATE_CONTRACT_ID,
        "numeric": numeric,
        "items": {"independent": independent_item},
    }

    import pytest

    with pytest.raises(ValueError, match="independent"):
        TFTPolicy._validate_semantic_state_finite(
            semantic_state, torch.zeros((2, 1), dtype=torch.float32)
        )
