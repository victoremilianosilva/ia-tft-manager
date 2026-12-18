#!/usr/bin/env python3
"""Compare PyTorch Adam single-tensor and foreach CPU update paths.

Uses the real TFTPolicy parameter shapes and the training Adam hyperparameters.
Gradients are deterministic and preallocated so the timed region measures only
optimizer.step(), not synthetic-gradient construction or model forward/backward.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import platform
import statistics
import time

os.environ.setdefault("TFT_GRU_COMPILE", "0")

import torch

from policy import TFTPolicy


def make_optimizer(model: TFTPolicy, foreach: bool) -> torch.optim.Adam:
    return torch.optim.Adam(
        model.parameters(),
        lr=3e-4,
        eps=1e-5,
        betas=(0.9, 0.999),
        weight_decay=0.0,
        foreach=foreach,
        fused=False,
    )


def prepare_gradients(model: TFTPolicy) -> None:
    for index, parameter in enumerate(model.parameters()):
        parameter.grad = torch.full_like(
            parameter, 1e-3 + (index % 17) * 1e-5
        )


def synchronize(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def run_mode(
    model: TFTPolicy,
    *,
    foreach: bool,
    warmup: int,
    iterations: int,
    device: torch.device,
) -> tuple[dict[str, float], torch.optim.Adam]:
    optimizer = make_optimizer(model, foreach)
    prepare_gradients(model)

    for _ in range(warmup):
        optimizer.step()
    synchronize(device)

    samples_ms = []
    for _ in range(iterations):
        synchronize(device)
        started = time.perf_counter()
        optimizer.step()
        synchronize(device)
        samples_ms.append((time.perf_counter() - started) * 1000.0)

    return {
        "median_ms": statistics.median(samples_ms),
        "mean_ms": statistics.fmean(samples_ms),
        "min_ms": min(samples_ms),
        "max_ms": max(samples_ms),
    }, optimizer


def max_state_difference(
    left_model: TFTPolicy,
    left_optimizer: torch.optim.Adam,
    right_model: TFTPolicy,
    right_optimizer: torch.optim.Adam,
) -> dict[str, float]:
    parameter_diff = 0.0
    exp_avg_diff = 0.0
    exp_avg_sq_diff = 0.0

    for left, right in zip(left_model.parameters(), right_model.parameters()):
        parameter_diff = max(
            parameter_diff,
            float((left.detach() - right.detach()).abs().max().item()),
        )
        left_state = left_optimizer.state[left]
        right_state = right_optimizer.state[right]
        exp_avg_diff = max(
            exp_avg_diff,
            float((left_state["exp_avg"] - right_state["exp_avg"]).abs().max().item()),
        )
        exp_avg_sq_diff = max(
            exp_avg_sq_diff,
            float((left_state["exp_avg_sq"] - right_state["exp_avg_sq"]).abs().max().item()),
        )

    return {
        "parameters_max_abs": parameter_diff,
        "exp_avg_max_abs": exp_avg_diff,
        "exp_avg_sq_max_abs": exp_avg_sq_diff,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--iterations", type=int, default=30)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--seed", type=int, default=20261218)
    args = parser.parse_args()

    if args.warmup < 1 or args.iterations < 2:
        parser.error("--warmup must be >= 1 and --iterations must be >= 2")

    if args.device == "cuda" and not torch.cuda.is_available():
        parser.error("CUDA was requested but is not available")
    device = torch.device(args.device)

    torch.manual_seed(args.seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(args.seed)

    base = TFTPolicy(1, [9, 5, 9, 28, 28, 28]).to(device)
    single_model = copy.deepcopy(base)
    foreach_model = copy.deepcopy(base)

    single, single_optimizer = run_mode(
        single_model,
        foreach=False,
        warmup=args.warmup,
        iterations=args.iterations,
        device=device,
    )
    foreach, foreach_optimizer = run_mode(
        foreach_model,
        foreach=True,
        warmup=args.warmup,
        iterations=args.iterations,
        device=device,
    )

    diff = max_state_difference(
        single_model, single_optimizer, foreach_model, foreach_optimizer
    )
    tolerance = 1e-6
    parity = all(value <= tolerance for value in diff.values())
    speedup_pct = (
        (single["median_ms"] - foreach["median_ms"])
        / single["median_ms"] * 100.0
        if single["median_ms"] > 0 else 0.0
    )

    print(json.dumps({
        "benchmark": "tft_policy.adam_step",
        "torch_version": torch.__version__,
        "python_version": platform.python_version(),
        "device": str(device),
        "parameter_count": sum(p.numel() for p in base.parameters()),
        "warmup": args.warmup,
        "iterations": args.iterations,
        "single_tensor": single,
        "foreach": foreach,
        "foreach_speedup_pct": speedup_pct,
        "numerical_parity": parity,
        "max_abs_difference": diff,
        "parity_tolerance": tolerance,
    }, indent=2))
    return 0 if parity else 2


if __name__ == "__main__":
    raise SystemExit(main())
