import torch
import torch.nn.functional as F

from policy import TFTPolicy
from policy import STRATEGY_CHOICES


ACTION_DIMS = [9, 5, 9, 28, 28, 28]


def _assert_output_and_gradient_equivalence(reference, optimized, inputs, *, atol=1e-6, rtol=1e-5):
    torch.testing.assert_close(optimized, reference, atol=atol, rtol=rtol)
    reference_grads = torch.autograd.grad(
        reference.sum(), inputs, retain_graph=True, allow_unused=False
    )
    optimized_grads = torch.autograd.grad(
        optimized.sum(), inputs, allow_unused=False
    )
    assert len(optimized_grads) == len(reference_grads)
    for actual, expected in zip(optimized_grads, reference_grads):
        torch.testing.assert_close(actual, expected, atol=atol, rtol=rtol)


def test_candidate_head_factorization_preserves_outputs_and_gradients():
    torch.manual_seed(20261217)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    batch_size, slots = 5, 7

    for head in (policy.shop_head, policy.sell_head):
        conditioned = torch.randn(
            batch_size, policy.fusion[-2].out_features + policy.num_action_types,
            requires_grad=True,
        )
        candidates = torch.randn(
            batch_size, slots, policy.candidate_feature_dim, requires_grad=True
        )

        expanded_context = conditioned.unsqueeze(1).expand(-1, slots, -1)
        joined = torch.cat((expanded_context, candidates), dim=-1)
        reference = head(joined.reshape(batch_size * slots, -1)).reshape(
            batch_size, slots
        )
        optimized = policy._candidate_logits(head, conditioned, candidates)

        parameters = tuple(head.parameters())
        _assert_output_and_gradient_equivalence(
            reference, optimized, (conditioned, candidates, *parameters)
        )


def test_composition_candidate_factorization_preserves_outputs_and_gradients():
    torch.manual_seed(20261218)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    batch_size, candidates_count = 4, 9
    recurrent_features = torch.randn(
        batch_size, policy.recurrent_hidden_size, requires_grad=True
    )
    candidate_features = torch.randn(batch_size, candidates_count, 16, requires_grad=True)
    selected_strategies = torch.tensor([0, 1, 3, 4], dtype=torch.long)

    candidate_embeddings = policy.composition_candidate_encoder(candidate_features)
    context = recurrent_features.unsqueeze(1).expand_as(candidate_embeddings)
    strategy_context = F.one_hot(
        selected_strategies, num_classes=len(STRATEGY_CHOICES)
    ).to(dtype=recurrent_features.dtype).unsqueeze(1).expand(
        -1, candidates_count, -1
    )
    reference = policy.composition_candidate_scorer(
        torch.cat((context, candidate_embeddings, strategy_context), dim=-1)
    ).squeeze(-1)
    optimized = policy._composition_candidate_logits(
        recurrent_features, candidate_features, selected_strategies
    )

    parameters = (
        *policy.composition_candidate_encoder.parameters(),
        *policy.composition_candidate_scorer.parameters(),
    )
    _assert_output_and_gradient_equivalence(
        reference,
        optimized,
        (recurrent_features, candidate_features, *parameters),
        atol=2e-6,
        rtol=2e-5,
    )
