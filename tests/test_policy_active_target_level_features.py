import torch

from action_contract import ACTION_DIMS
from policy import TFTPolicy
from semantic_observation import SEMANTIC_NUMERIC_DIM


def _semantic_numeric(batch_size=8):
    generator = torch.Generator().manual_seed(768)
    numeric = torch.rand(
        batch_size, SEMANTIC_NUMERIC_DIM, generator=generator,
        dtype=torch.float32,
    )
    # Current level is encoded in numeric[6] as level / 10. Exercise both
    # boundaries and ordinary levels while keeping the native tensor finite.
    numeric[:, 6] = torch.tensor(
        [0.1, 0.2, 0.4, 0.7, 1.0, 0.3, 0.8, 0.5],
        dtype=torch.float32,
    )
    return numeric


def test_active_target_level_features_match_full_candidate_gather_and_gradients():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16)
    numeric_reference = _semantic_numeric().requires_grad_(True)
    numeric_direct = numeric_reference.detach().clone().requires_grad_(True)
    active_levels = torch.tensor([1, 2, 4, 7, 10, -1, 8, 5], dtype=torch.long)

    candidates, candidate_mask = policy._target_level_candidate_features(
        {"numeric": numeric_reference}
    )
    selected_indices = active_levels.clamp(min=1, max=10) - 1
    reference = candidates.gather(
        1, selected_indices.view(-1, 1, 1).expand(-1, 1, 16)
    ).squeeze(1)
    known = (active_levels >= 1) & candidate_mask.any(dim=-1)
    reference = reference * known.to(reference.dtype).unsqueeze(-1)

    direct = policy._active_target_level_features(
        {"numeric": numeric_direct}, active_levels
    )
    torch.testing.assert_close(direct, reference, atol=0.0, rtol=0.0)

    weights = torch.randn(reference.shape, generator=torch.Generator().manual_seed(991))
    (reference * weights).sum().backward()
    (direct * weights).sum().backward()
    torch.testing.assert_close(
        numeric_direct.grad, numeric_reference.grad, atol=0.0, rtol=0.0
    )


def test_active_target_level_unknown_rows_are_zero_and_invalid_levels_rejected():
    policy = TFTPolicy(obs_dim=1, action_dims=None, hidden_size=16)
    numeric = _semantic_numeric()
    unknown = torch.full((numeric.shape[0],), -1, dtype=torch.long)
    actual = policy._active_target_level_features({"numeric": numeric}, unknown)
    assert torch.count_nonzero(actual) == 0

    invalid = unknown.clone()
    invalid[0] = 11
    try:
        policy._active_target_level_features({"numeric": numeric}, invalid)
    except ValueError as exc:
        assert "active_target_levels" in str(exc)
    else:
        raise AssertionError("Expected out-of-range active target level to fail.")
