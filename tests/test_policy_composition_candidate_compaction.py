import copy

import torch

from action_contract import ACTION_DIMS
from policy import TFTPolicy


def _policy():
    torch.manual_seed(768)
    return TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16)


def _inputs(density):
    generator = torch.Generator().manual_seed(991)
    recurrent = torch.randn(8, 16, generator=generator)
    candidates = torch.randn(8, 32, 16, generator=generator)
    strategies = torch.randint(0, 5, (8,), generator=generator)
    mask = torch.rand(8, 32, generator=generator) < density
    mask[:, 0] = True
    return recurrent, candidates, strategies, mask


def test_compacted_composition_logits_match_dense_valid_logits_and_gradients():
    dense_policy = _policy()
    compact_policy = copy.deepcopy(dense_policy)
    recurrent, candidates, strategies, mask = _inputs(0.50)

    dense_recurrent = recurrent.clone().requires_grad_(True)
    dense_candidates = candidates.clone().requires_grad_(True)
    dense_logits = dense_policy._composition_candidate_logits(
        dense_recurrent, dense_candidates, strategies
    )
    dense_loss = dense_logits.masked_select(mask).square().sum()
    dense_loss.backward()

    compact_recurrent = recurrent.clone().requires_grad_(True)
    compact_candidates = candidates.clone().requires_grad_(True)
    compact_logits = compact_policy._composition_candidate_logits(
        compact_recurrent, compact_candidates, strategies, candidate_mask=mask
    )
    compact_loss = compact_logits.masked_select(mask).square().sum()
    compact_loss.backward()

    torch.testing.assert_close(
        dense_logits[mask], compact_logits[mask], atol=1e-6, rtol=1e-6
    )
    torch.testing.assert_close(
        dense_recurrent.grad, compact_recurrent.grad, atol=1e-6, rtol=1e-6
    )
    torch.testing.assert_close(
        dense_candidates.grad, compact_candidates.grad, atol=1e-6, rtol=1e-6
    )
    for dense_parameter, compact_parameter in zip(
        dense_policy.parameters(), compact_policy.parameters()
    ):
        if dense_parameter.grad is None or compact_parameter.grad is None:
            assert dense_parameter.grad is None and compact_parameter.grad is None
        else:
            torch.testing.assert_close(
                dense_parameter.grad, compact_parameter.grad,
                atol=1e-5, rtol=1e-4,
            )


def test_dense_composition_path_is_used_for_nearly_full_masks():
    policy = _policy()
    recurrent, candidates, strategies, _ = _inputs(1.0)
    mask = torch.ones(8, 32, dtype=torch.bool)
    mask[0, 0] = False

    actual = policy._composition_candidate_logits(
        recurrent, candidates, strategies, candidate_mask=mask
    )
    expected = policy._composition_candidate_logits(
        recurrent, candidates, strategies
    )
    torch.testing.assert_close(actual, expected)


def test_composition_candidate_mask_requires_a_legal_candidate_per_row():
    policy = _policy()
    recurrent, candidates, strategies, mask = _inputs(0.5)
    mask[0] = False

    try:
        policy._composition_candidate_logits(
            recurrent, candidates, strategies, candidate_mask=mask
        )
    except ValueError as exc:
        assert "at least one legal candidate" in str(exc)
    else:
        raise AssertionError("Expected invalid empty candidate row to be rejected.")
