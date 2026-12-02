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
