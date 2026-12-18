import copy

import torch
import torch.nn.functional as F

from action_contract import ACTION_DIMS
from policy import TFTPolicy


def _make_policy():
    torch.manual_seed(768)
    return TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16)


def _legacy_shop_opportunity(policy, type_logits, action_features, candidates, masks):
    batch_size = action_features.shape[0]
    buy_types = torch.zeros(batch_size, dtype=torch.long, device=action_features.device)
    buy_onehot = F.one_hot(
        buy_types, num_classes=policy.num_action_types
    ).to(dtype=action_features.dtype)
    buy_conditioned = torch.cat([action_features, buy_onehot], dim=-1)
    opportunity_logits = policy._candidate_logits(
        policy.shop_head, buy_conditioned, candidates
    )
    legal = masks["shop_mask"].to(device=action_features.device, dtype=torch.bool)
    legal_count = legal.sum(dim=-1)
    masked = opportunity_logits.masked_fill(
        ~legal, torch.finfo(opportunity_logits.dtype).min
    )
    pooled = torch.logsumexp(masked, dim=-1) - legal_count.clamp_min(1).to(
        dtype=opportunity_logits.dtype
    ).log()
    pooled = torch.where(legal_count > 0, pooled, torch.zeros_like(pooled))
    adjusted = type_logits.clone()
    adjusted[:, 0] = adjusted[:, 0] + pooled
    return adjusted, opportunity_logits


def test_shop_opportunity_logits_can_be_reused_for_buy_slot_scoring():
    policy = _make_policy()
    batch_size = 4
    slots = ACTION_DIMS[1]
    features = torch.randn(batch_size, 16)
    candidates = torch.randn(batch_size, slots, policy.candidate_feature_dim)
    type_logits = torch.randn(batch_size, policy.num_action_types)
    masks = {
        "shop_mask": torch.rand(batch_size, slots) > 0.25,
    }
    masks["shop_mask"][:, 0] = True

    adjusted, opportunity_logits = policy._add_shop_opportunity_to_buy_logit(
        type_logits, features, candidates, masks
    )
    expected_adjusted, expected_opportunity = _legacy_shop_opportunity(
        policy, type_logits, features, candidates, masks
    )

    torch.testing.assert_close(adjusted, expected_adjusted)
    torch.testing.assert_close(opportunity_logits, expected_opportunity)

    buy_indices = torch.tensor([0, 2], dtype=torch.long)
    buy_onehot = F.one_hot(
        torch.zeros(len(buy_indices), dtype=torch.long),
        num_classes=policy.num_action_types,
    ).to(dtype=features.dtype)
    conditioned_buy = torch.cat([features.index_select(0, buy_indices), buy_onehot], dim=-1)
    legacy_buy_logits = policy._candidate_logits(
        policy.shop_head,
        conditioned_buy,
        candidates.index_select(0, buy_indices),
    )
    torch.testing.assert_close(
        opportunity_logits.index_select(0, buy_indices),
        legacy_buy_logits,
    )


def test_shop_opportunity_reuse_preserves_parameter_and_input_gradients():
    policy_reuse = _make_policy()
    policy_legacy = copy.deepcopy(policy_reuse)
    batch_size = 4
    slots = ACTION_DIMS[1]
    buy_indices = torch.tensor([0, 2], dtype=torch.long)
    masks = {"shop_mask": torch.rand(batch_size, slots) > 0.2}
    masks["shop_mask"][:, 0] = True

    features_reuse = torch.randn(batch_size, 16, requires_grad=True)
    candidates_reuse = torch.randn(
        batch_size, slots, policy_reuse.candidate_feature_dim, requires_grad=True
    )
    type_logits_reuse = torch.randn(
        batch_size, policy_reuse.num_action_types, requires_grad=True
    )
    adjusted_reuse, opportunity_reuse = policy_reuse._add_shop_opportunity_to_buy_logit(
        type_logits_reuse, features_reuse, candidates_reuse, masks
    )
    loss_reuse = adjusted_reuse.square().sum()
    loss_reuse = loss_reuse + opportunity_reuse.index_select(0, buy_indices).square().sum()
    loss_reuse.backward()

    features_legacy = features_reuse.detach().clone().requires_grad_(True)
    candidates_legacy = candidates_reuse.detach().clone().requires_grad_(True)
    type_logits_legacy = type_logits_reuse.detach().clone().requires_grad_(True)
    adjusted_legacy, _ = _legacy_shop_opportunity(
        policy_legacy, type_logits_legacy, features_legacy, candidates_legacy, masks
    )
    buy_onehot = F.one_hot(
        torch.zeros(len(buy_indices), dtype=torch.long),
        num_classes=policy_legacy.num_action_types,
    ).to(dtype=features_legacy.dtype)
    conditioned_buy = torch.cat(
        [features_legacy.index_select(0, buy_indices), buy_onehot], dim=-1
    )
    recomputed_buy_logits = policy_legacy._candidate_logits(
        policy_legacy.shop_head,
        conditioned_buy,
        candidates_legacy.index_select(0, buy_indices),
    )
    loss_legacy = adjusted_legacy.square().sum() + recomputed_buy_logits.square().sum()
    loss_legacy.backward()

    torch.testing.assert_close(features_reuse.grad, features_legacy.grad)
    torch.testing.assert_close(candidates_reuse.grad, candidates_legacy.grad)
    torch.testing.assert_close(type_logits_reuse.grad, type_logits_legacy.grad)
    for reused, legacy in zip(policy_reuse.parameters(), policy_legacy.parameters()):
        if reused.grad is None or legacy.grad is None:
            assert reused.grad is None and legacy.grad is None
        else:
            torch.testing.assert_close(reused.grad, legacy.grad)


def test_shop_opportunity_helper_returns_no_candidate_logits_without_masks():
    policy = _make_policy()
    features = torch.randn(2, 16)
    type_logits = torch.randn(2, policy.num_action_types)
    candidates = torch.randn(2, ACTION_DIMS[1], policy.candidate_feature_dim)

    adjusted, opportunity_logits = policy._add_shop_opportunity_to_buy_logit(
        type_logits, features, candidates, masks=None
    )

    assert opportunity_logits is None
    assert adjusted is type_logits
