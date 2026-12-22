#!/usr/bin/env python3
"""Isolated GRUCell/BPTT microbenchmark for the recurrent PPO memory.

This complements scripts/profile_training_pipeline.py: the latter measures the
real end-to-end PPO path, while this script isolates recurrent forward and
backward costs over controlled sequence lengths and agent batch sizes.

No policy parameters, rollout data, or training checkpoints are modified.
"""
from __future__ import annotations

import argparse
import json
import platform
import statistics
import time
from pathlib import Path

import torch
from torch import nn


def synchronize(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, round((len(ordered) - 1) * fraction))]


def summarize(values: list[float]) -> dict[str, float]:
    return {
        "mean_ms": round(statistics.fmean(values), 4),
        "median_ms": round(statistics.median(values), 4),
        "p95_ms": round(percentile(values, 0.95), 4),
        "min_ms": round(min(values), 4),
        "max_ms": round(max(values), 4),
    }


def recurrent_forward(cell: nn.GRUCell, inputs: torch.Tensor,
                      initial_state: torch.Tensor) -> torch.Tensor:
    state = initial_state
    states = []
    for step in range(inputs.shape[0]):
        state = cell(inputs[step], state)
        states.append(state)
    return torch.stack(states, dim=0)


def run_case(
    *,
    cell: nn.GRUCell,
    sequence_length: int,
    batch_size: int,
    hidden_size: int,
    device: torch.device,
    warmup: int,
    repetitions: int,
) -> dict:
    inputs = torch.randn(sequence_length, batch_size, hidden_size, device=device)
    initial_state = torch.zeros(batch_size, hidden_size, device=device)

    def inference_once() -> None:
        with torch.no_grad():
            recurrent_forward(cell, inputs, initial_state)

    def training_once() -> tuple[float, float]:
        cell.zero_grad(set_to_none=True)
        sequence_input = inputs.detach().requires_grad_(True)
        start = time.perf_counter()
        outputs = recurrent_forward(cell, sequence_input, initial_state)
        synchronize(device)
        forward_ms = (time.perf_counter() - start) * 1000.0

        # A loss on the final state forces gradients to traverse every
        # recurrent transition: this is the BPTT path being measured.
        loss = outputs[-1].float().square().mean()
        synchronize(device)
        start = time.perf_counter()
        loss.backward()
        synchronize(device)
        backward_ms = (time.perf_counter() - start) * 1000.0

        if sequence_input.grad is None or not torch.isfinite(sequence_input.grad).all():
            raise RuntimeError("BPTT did not produce finite gradients for every input step")
        if sequence_input.grad[0].abs().sum().item() == 0.0:
            raise RuntimeError("No gradient reached the first recurrent input step")
        return forward_ms, backward_ms

    for _ in range(warmup):
        inference_once()
        training_once()

    forward_samples: list[float] = []
    backward_samples: list[float] = []
    inference_samples: list[float] = []

    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)

    for _ in range(repetitions):
        synchronize(device)
        start = time.perf_counter()
        inference_once()
        synchronize(device)
        inference_samples.append((time.perf_counter() - start) * 1000.0)

        forward_ms, backward_ms = training_once()
        forward_samples.append(forward_ms)
        backward_samples.append(backward_ms)

    total = [f + b for f, b in zip(forward_samples, backward_samples)]
    result = {
        "sequence_length": sequence_length,
        "batch_size_agents": batch_size,
        "hidden_size": hidden_size,
        "inference_forward": summarize(inference_samples),
        "training_forward": summarize(forward_samples),
        "bptt_backward": summarize(backward_samples),
        "forward_plus_backward": summarize(total),
        "agent_steps_per_second": round(
            (sequence_length * batch_size) / (statistics.median(total) / 1000.0), 2
        ),
        "peak_cuda_memory_bytes": (
            int(torch.cuda.max_memory_allocated(device))
            if device.type == "cuda" else None
        ),
    }
    return result


def parse_int_list(value: str, name: str) -> list[int]:
    try:
        parsed = [int(part.strip()) for part in value.split(",") if part.strip()]
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"{name} must be comma-separated integers") from exc
    if not parsed or any(item <= 0 for item in parsed):
        raise argparse.ArgumentTypeError(f"{name} values must all be positive")
    return parsed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sequence-lengths", default="8,16,32,64")
    parser.add_argument(
        "--batch-sizes", default="8,16,32",
        help="Number of player streams in a minibatch (8 players per lobby by default)",
    )
    parser.add_argument("--hidden-size", type=int, default=512)
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--repetitions", type=int, default=30)
    parser.add_argument("--device", default="auto", choices=("auto", "cpu", "cuda"))
    parser.add_argument("--seed", type=int, default=20261209)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    if args.hidden_size <= 0 or args.warmup < 0 or args.repetitions < 3:
        parser.error("hidden-size must be positive, warmup non-negative, repetitions >= 3")
    if args.device == "cuda" and not torch.cuda.is_available():
        parser.error("--device cuda requested but CUDA is unavailable")
    device = torch.device(
        "cuda" if args.device == "cuda" or
        (args.device == "auto" and torch.cuda.is_available()) else "cpu"
    )

    torch.manual_seed(args.seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(args.seed)

    # Same recurrent primitive and hidden width used by TFTPolicy.
    cell = nn.GRUCell(args.hidden_size, args.hidden_size).to(device)
    cell.eval()

    cases = []
    for batch_size in parse_int_list(args.batch_sizes, "batch-sizes"):
        for sequence_length in parse_int_list(args.sequence_lengths, "sequence-lengths"):
            cases.append(run_case(
                cell=cell,
                sequence_length=sequence_length,
                batch_size=batch_size,
                hidden_size=args.hidden_size,
                device=device,
                warmup=args.warmup,
                repetitions=args.repetitions,
            ))

    report = {
        "benchmark": "recurrent_grucell_bptt",
        "description": (
            "Isolated GRUCell recurrent forward and full temporal backward; "
            "complementary to the end-to-end PPO training pipeline profiler."
        ),
        "seed": args.seed,
        "device": str(device),
        "torch_version": torch.__version__,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "cuda_device": (
            torch.cuda.get_device_name(device) if device.type == "cuda" else None
        ),
        "hidden_size": args.hidden_size,
        "warmup": args.warmup,
        "repetitions": args.repetitions,
        "cases": cases,
    }
    payload = json.dumps(report, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
