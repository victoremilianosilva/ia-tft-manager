"""Benchmark dense vs mask-compacted composition candidate scoring.

Run from the repository root:
    python scripts/benchmark_composition_candidate_scorer.py --device cpu

The compact path scores only legal candidates and scatters their logits back to
the original [batch, options] layout. The script verifies output/gradient parity
on legal entries before reporting forward+backward timings.
"""
from __future__ import annotations

import argparse
import copy
import statistics
import time

import torch
import torch.nn.functional as F

from policy import TFTPolicy


ACTION_DIMS = [9, 5, 9, 28, 28, 28]


def _compact_logits(policy, recurrent, candidates, strategies, candidate_mask):
    if (
        not isinstance(candidates, torch.Tensor)
        or candidates.ndim != 3
        or candidates.shape[0] != recurrent.shape[0]
        or candidates.shape[-1] != 16
        or candidates.device != recurrent.device
        or candidates.dtype != torch.float32
        or not torch.isfinite(candidates).all()
    ):
        raise ValueError("Composition candidate features must be finite float32 [batch, options, 16].")
    policy._validate_previous_strategies(
        strategies, (recurrent.shape[0],), recurrent.device
    )
    if (strategies < 0).any():
        raise ValueError("Composition selection requires a selected strategic posture.")
    if (
        not isinstance(candidate_mask, torch.Tensor)
        or candidate_mask.dtype != torch.bool
        or tuple(candidate_mask.shape) != tuple(candidates.shape[:2])
        or candidate_mask.device != recurrent.device
        or not candidate_mask.any(dim=-1).all()
    ):
        raise ValueError("Every row requires at least one legal composition candidate.")
    rows, columns = candidate_mask.nonzero(as_tuple=True)
    selected_candidates = candidates[rows, columns]
    candidate_embeddings = policy.composition_candidate_encoder(selected_candidates)
    strategy_context = F.one_hot(
        strategies.index_select(0, rows),
        num_classes=policy.composition_candidate_scorer[0].in_features
        - policy.recurrent_hidden_size
        - candidate_embeddings.shape[-1],
    ).to(dtype=recurrent.dtype)
    context = recurrent.index_select(0, rows)
    selected_logits = policy.composition_candidate_scorer(
        torch.cat((context, candidate_embeddings, strategy_context), dim=-1)
    ).squeeze(-1)
    return candidates.new_zeros(candidate_mask.shape).index_put(
        (rows, columns), selected_logits
    )


def _make_inputs(batch, options, density, device, seed):
    generator = torch.Generator(device=device).manual_seed(seed)
    recurrent = torch.randn(
        batch, 512, generator=generator, device=device, dtype=torch.float32
    )
    candidates = torch.randn(
        batch, options, 16, generator=generator, device=device, dtype=torch.float32
    )
    strategies = torch.randint(
        0, 5, (batch,), generator=generator, device=device, dtype=torch.long
    )
    mask = torch.rand(
        batch, options, generator=generator, device=device
    ) < density
    # Every row must retain at least one legal candidate.
    mask[:, 0] = True
    return recurrent, candidates, strategies, mask


def _run_once(policy, recurrent, candidates, strategies, mask, compact):
    policy.zero_grad(set_to_none=True)
    recurrent_input = recurrent.detach().clone().requires_grad_(True)
    candidate_input = candidates.detach().clone().requires_grad_(True)
    if compact:
        logits = _compact_logits(
            policy, recurrent_input, candidate_input, strategies, mask
        )
    else:
        logits = policy._composition_candidate_logits(
            recurrent_input, candidate_input, strategies
        )
    loss = logits.masked_select(mask).sum()
    loss.backward()
    return (
        logits.detach(),
        recurrent_input.grad.detach(),
        candidate_input.grad.detach(),
        {
            name: parameter.grad.detach().clone()
            for name, parameter in policy.named_parameters()
            if parameter.grad is not None
        },
    )


def _median_ms(policy, inputs, mask, compact, warmup, iterations):
    recurrent, candidates, strategies, _ = inputs
    def synchronize_if_cuda():
        if recurrent.device.type == "cuda":
            torch.cuda.synchronize(recurrent.device)

    for _ in range(warmup):
        _run_once(policy, recurrent, candidates, strategies, mask, compact)
    synchronize_if_cuda()
    samples = []
    for _ in range(iterations):
        # CUDA kernels are asynchronous; synchronize both boundaries so the
        # wall-clock sample includes the complete forward + backward workload.
        synchronize_if_cuda()
        start = time.perf_counter()
        _run_once(policy, recurrent, candidates, strategies, mask, compact)
        synchronize_if_cuda()
        samples.append((time.perf_counter() - start) * 1000.0)
    return statistics.median(samples)


def _benchmark_case(batch, options, density, args, seed):
    inputs = _make_inputs(batch, options, density, args.device, seed)
    recurrent, candidates, strategies, mask = inputs
    dense_policy = TFTPolicy(
        obs_dim=1, action_dims=ACTION_DIMS, hidden_size=512
    ).to(args.device)
    compact_policy = copy.deepcopy(dense_policy)

    dense = _run_once(
        dense_policy, recurrent, candidates, strategies, mask, compact=False
    )
    compact = _run_once(
        compact_policy, recurrent, candidates, strategies, mask, compact=True
    )
    torch.testing.assert_close(
        dense[0][mask], compact[0][mask], atol=1e-6, rtol=1e-6
    )
    torch.testing.assert_close(dense[1], compact[1], atol=1e-6, rtol=1e-6)
    torch.testing.assert_close(dense[2], compact[2], atol=1e-6, rtol=1e-6)
    if dense[3].keys() != compact[3].keys():
        raise AssertionError("Dense and compact paths produced different parameter gradients.")
    for name in dense[3]:
        # Compact scoring changes float32 accumulation order for parameter
        # gradients. Keep this tolerance tight but allow the measured ~2e-6
        # round-off difference; outputs and input gradients remain stricter.
        torch.testing.assert_close(
            dense[3][name], compact[3][name], atol=1e-5, rtol=1e-4,
            msg=lambda msg: f"{name}: {msg}",
        )

    dense_ms = _median_ms(
        dense_policy, inputs, mask, False, args.warmup, args.iterations
    )
    compact_ms = _median_ms(
        compact_policy, inputs, mask, True, args.warmup, args.iterations
    )
    legal = int(mask.sum().item())
    total = batch * options
    speedup = (1.0 - compact_ms / dense_ms) * 100.0
    print(
        f"B={batch:2d} O={options:2d} legal={legal:4d}/{total:<4d} "
        f"({legal / total:5.1%}) dense={dense_ms:8.3f}ms "
        f"compact={compact_ms:8.3f}ms delta={speedup:+6.2f}% parity=OK"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--warmup", type=int, default=3)
    parser.add_argument("--iterations", type=int, default=9)
    parser.add_argument("--threads", type=int, default=0)
    parser.add_argument("--seed", type=int, default=768)
    args = parser.parse_args()
    if args.device == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA was requested but is not available.")
    if args.threads > 0:
        torch.set_num_threads(args.threads)

    print(
        f"device={args.device} torch={torch.__version__} "
        f"threads={torch.get_num_threads()} warmup={args.warmup} "
        f"iterations={args.iterations}"
    )
    for options, densities in (
        (32, (0.25, 0.50, 0.75, 0.80, 0.90, 0.95, 0.98, 1.0)),
        (10, (0.40, 0.70, 0.90, 1.0)),
    ):
        for index, density in enumerate(densities):
            _benchmark_case(
                batch=32, options=options, density=density, args=args,
                seed=args.seed + index + options,
            )


if __name__ == "__main__":
    main()
