#!/usr/bin/env python3
"""Compare eager and compiled recurrent PPO sequence implementations.

The reference path matches TFTPolicy._run_recurrent_sequence: one batched
input-side projection, followed by the exact GRUCell gate equations in a
sequential loop. No policy/checkpoint/optimizer state is modified.

Variants:
  - manual_eager: production sequence algorithm, eager execution
  - cell_eager: nn.GRUCell called once per timestep
  - manual_compile: the complete production sequence algorithm compiled
  - cell_compile: nn.GRUCell compiled, called once per timestep

The script checks forward values and gradients before timing each case. Compile
warmup is excluded from measured samples; cold compile time is reported
separately. The loss uses all timestep outputs, matching sequence-wide PPO
training more closely than a final-state-only microbenchmark.
"""
from __future__ import annotations

import argparse
import copy
import json
import platform
import statistics
import time
from pathlib import Path
from typing import Callable

import torch
from torch import nn
from torch.nn import functional as F


def manual_sequence(
    encoded: torch.Tensor,
    initial: torch.Tensor,
    episode_start: torch.Tensor,
    weight_ih: torch.Tensor,
    weight_hh: torch.Tensor,
    bias_ih: torch.Tensor,
    bias_hh: torch.Tensor,
) -> torch.Tensor:
    """Exact batched-input-projection algorithm used by TFTPolicy today."""
    input_gates = F.linear(encoded, weight_ih, bias_ih)
    hidden = initial
    outputs = []
    for time_index in range(encoded.shape[0]):
        hidden = hidden * (~episode_start[time_index]).to(
            dtype=encoded.dtype
        ).unsqueeze(-1)
        hidden_gates = F.linear(hidden, weight_hh, bias_hh)
        input_reset, input_update, input_new = input_gates[time_index].chunk(3, dim=-1)
        hidden_reset, hidden_update, hidden_new = hidden_gates.chunk(3, dim=-1)
        reset_gate = torch.sigmoid(input_reset + hidden_reset)
        update_gate = torch.sigmoid(input_update + hidden_update)
        new_gate = torch.tanh(input_new + reset_gate * hidden_new)
        hidden = new_gate + update_gate * (hidden - new_gate)
        outputs.append(hidden)
    return torch.stack(outputs, dim=0)


def cell_sequence(
    cell: nn.GRUCell,
    encoded: torch.Tensor,
    initial: torch.Tensor,
    episode_start: torch.Tensor,
) -> torch.Tensor:
    hidden = initial
    outputs = []
    for time_index in range(encoded.shape[0]):
        hidden = hidden * (~episode_start[time_index]).to(
            dtype=encoded.dtype
        ).unsqueeze(-1)
        hidden = cell(encoded[time_index], hidden)
        outputs.append(hidden)
    return torch.stack(outputs, dim=0)


def sync(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def stats(samples: list[float]) -> dict[str, float]:
    return {
        "median_ms": round(statistics.median(samples), 4),
        "mean_ms": round(statistics.fmean(samples), 4),
        "min_ms": round(min(samples), 4),
        "max_ms": round(max(samples), 4),
    }


def make_inputs(
    *, sequence_length: int, batch_size: int, hidden_size: int,
    device: torch.device, seed: int,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    generator = torch.Generator(device=device)
    generator.manual_seed(seed)
    encoded = torch.randn(
        sequence_length, batch_size, hidden_size, device=device, generator=generator
    )
    initial = torch.randn(batch_size, hidden_size, device=device, generator=generator)
    # Include resets at the first step and deterministic mid-sequence positions.
    episode_start = torch.rand(
        sequence_length, batch_size, device=device, generator=generator
    ) < 0.08
    episode_start[0] = True
    weights = torch.randn(
        sequence_length, batch_size, hidden_size, device=device, generator=generator
    )
    return encoded, initial, episode_start, weights


def clone_cell(source: nn.GRUCell, device: torch.device) -> nn.GRUCell:
    cell = copy.deepcopy(source).to(device)
    cell.train()
    return cell


def build_variants(
    base_cell: nn.GRUCell, mode: str
) -> dict[str, tuple[Callable, nn.GRUCell | None, bool]]:
    eager_manual_cell = clone_cell(base_cell, next(base_cell.parameters()).device)
    eager_cell = clone_cell(base_cell, next(base_cell.parameters()).device)
    compiled_manual_cell = clone_cell(base_cell, next(base_cell.parameters()).device)
    compiled_cell = clone_cell(base_cell, next(base_cell.parameters()).device)

    def manual_call(cell: nn.GRUCell, x, h, starts):
        return manual_sequence(
            x, h, starts, cell.weight_ih, cell.weight_hh, cell.bias_ih, cell.bias_hh
        )

    def cell_call(cell: nn.GRUCell, x, h, starts):
        return cell_sequence(cell, x, h, starts)

    variants: dict[str, tuple[Callable, nn.GRUCell | None, bool]] = {
        "manual_eager": (lambda x, h, s: manual_call(eager_manual_cell, x, h, s), eager_manual_cell, False),
        "cell_eager": (lambda x, h, s: cell_call(eager_cell, x, h, s), eager_cell, False),
    }

    compiled_manual = torch.compile(
        lambda x, h, s, wi, wh, bi, bh: manual_sequence(x, h, s, wi, wh, bi, bh),
        mode=mode,
    )
    variants["manual_compile"] = (
        lambda x, h, s: compiled_manual(
            x, h, s,
            compiled_manual_cell.weight_ih, compiled_manual_cell.weight_hh,
            compiled_manual_cell.bias_ih, compiled_manual_cell.bias_hh,
        ),
        compiled_manual_cell,
        True,
    )

    compiled_cell_call = torch.compile(compiled_cell, mode=mode)
    variants["cell_compile"] = (
        lambda x, h, s: cell_sequence(compiled_cell_call, x, h, s),
        compiled_cell,
        True,
    )
    return variants


def clone_leaf(tensor: torch.Tensor) -> torch.Tensor:
    return tensor.detach().clone().requires_grad_(True)


def parity_check(
    reference: tuple[torch.Tensor, torch.Tensor, nn.GRUCell],
    candidate_fn: Callable,
    candidate_cell: nn.GRUCell,
    encoded: torch.Tensor,
    initial: torch.Tensor,
    starts: torch.Tensor,
    weights: torch.Tensor,
    tolerance: float,
) -> dict[str, float]:
    ref_output, ref_loss, ref_cell = reference
    del ref_loss
    candidate_cell.zero_grad(set_to_none=True)
    x = clone_leaf(encoded)
    h = clone_leaf(initial)
    output = candidate_fn(x, h, starts)
    torch.testing.assert_close(output, ref_output, atol=tolerance, rtol=tolerance)
    (output * weights).sum().backward()

    # Reference gradients are populated by the caller before this function.
    input_diff = float((x.grad - reference[1]).abs().max().item())
    initial_diff = float((h.grad - reference[2]).abs().max().item())
    parameter_diffs = []
    for (_, parameter), (_, ref_gradient) in zip(
        candidate_cell.named_parameters(), reference[3]
    ):
        parameter_diffs.append(float((parameter.grad - ref_gradient).abs().max().item()))
    return {
        "output_max_abs": float((output.detach() - ref_output.detach()).abs().max().item()),
        "input_gradient_max_abs": input_diff,
        "initial_state_gradient_max_abs": initial_diff,
        "parameter_gradient_max_abs": max(parameter_diffs, default=0.0),
    }


def run_timing(
    fn: Callable,
    cell: nn.GRUCell,
    encoded: torch.Tensor,
    initial: torch.Tensor,
    starts: torch.Tensor,
    weights: torch.Tensor,
    device: torch.device,
    warmup: int,
    repetitions: int,
) -> dict[str, dict[str, float]]:
    def one_training_pass() -> tuple[float, float]:
        cell.zero_grad(set_to_none=True)
        x = clone_leaf(encoded)
        h = clone_leaf(initial)
        sync(device)
        started = time.perf_counter()
        output = fn(x, h, starts)
        sync(device)
        forward_ms = (time.perf_counter() - started) * 1000.0
        loss = (output * weights).sum() / output.numel()
        sync(device)
        started = time.perf_counter()
        loss.backward()
        sync(device)
        backward_ms = (time.perf_counter() - started) * 1000.0
        if x.grad is None or h.grad is None:
            raise RuntimeError("BPTT did not produce input and initial-state gradients")
        if not torch.isfinite(x.grad).all() or not torch.isfinite(h.grad).all():
            raise RuntimeError("BPTT produced non-finite gradients")
        return forward_ms, backward_ms

    for _ in range(warmup):
        one_training_pass()

    forwards, backwards, totals = [], [], []
    for _ in range(repetitions):
        forward_ms, backward_ms = one_training_pass()
        forwards.append(forward_ms)
        backwards.append(backward_ms)
        totals.append(forward_ms + backward_ms)
    return {
        "forward": stats(forwards),
        "backward": stats(backwards),
        "forward_plus_backward": stats(totals),
        "agent_steps_per_second": {
            "median": round(
                encoded.shape[0] * encoded.shape[1]
                / (statistics.median(totals) / 1000.0), 2
            )
        },
    }


def benchmark_case(
    *, sequence_length: int, batch_size: int, hidden_size: int,
    device: torch.device, warmup: int, repetitions: int, seed: int,
    compile_mode: str, tolerance: float,
) -> dict:
    encoded, initial, starts, weights = make_inputs(
        sequence_length=sequence_length, batch_size=batch_size,
        hidden_size=hidden_size, device=device, seed=seed,
    )
    base_cell = nn.GRUCell(hidden_size, hidden_size).to(device)
    base_cell.train()
    variants = build_variants(base_cell, compile_mode)

    # Build the reference output and gradients using the exact manual algorithm.
    ref_cell = clone_cell(base_cell, device)
    ref_x, ref_h = clone_leaf(encoded), clone_leaf(initial)
    ref_output = manual_sequence(
        ref_x, ref_h, starts, ref_cell.weight_ih, ref_cell.weight_hh,
        ref_cell.bias_ih, ref_cell.bias_hh,
    )
    (ref_output * weights).sum().backward()
    ref_gradients = [
        (name, parameter.grad.detach().clone())
        for name, parameter in ref_cell.named_parameters()
    ]
    reference = (ref_output.detach(), ref_x.grad.detach().clone(),
                 ref_h.grad.detach().clone(), ref_gradients)

    results = {}
    for name, (fn, cell, compiled) in variants.items():
        assert cell is not None
        compile_ms = None
        if compiled:
            # First invocation includes lazy torch.compile/Inductor compilation.
            cell.zero_grad(set_to_none=True)
            x, h = clone_leaf(encoded), clone_leaf(initial)
            sync(device)
            started = time.perf_counter()
            first_output = fn(x, h, starts)
            sync(device)
            compile_ms = round((time.perf_counter() - started) * 1000.0, 4)
            if not torch.isfinite(first_output).all():
                raise RuntimeError(f"{name} produced non-finite output during compile warmup")

        cell.zero_grad(set_to_none=True)
        check_x, check_h = clone_leaf(encoded), clone_leaf(initial)
        check_output = fn(check_x, check_h, starts)
        (check_output * weights).sum().backward()
        output_diff = float((check_output.detach() - reference[0]).abs().max().item())
        input_diff = float((check_x.grad - reference[1]).abs().max().item())
        initial_diff = float((check_h.grad - reference[2]).abs().max().item())
        param_diffs = [
            float((parameter.grad - ref_grad).abs().max().item())
            for (_, parameter), (_, ref_grad) in zip(cell.named_parameters(), ref_gradients)
        ]
        parity = {
            "output_max_abs": output_diff,
            "input_gradient_max_abs": input_diff,
            "initial_state_gradient_max_abs": initial_diff,
            "parameter_gradient_max_abs": max(param_diffs, default=0.0),
            "tolerance": tolerance,
            "passed": max(output_diff, input_diff, initial_diff, *param_diffs) <= tolerance,
        }
        if not parity["passed"]:
            raise RuntimeError(f"{name} failed numerical/gradient parity: {parity}")

        timing = run_timing(
            fn, cell, encoded, initial, starts, weights, device, warmup, repetitions
        )
        results[name] = {
            "compiled": compiled,
            "first_call_ms_including_compile_if_applicable": compile_ms,
            "parity": parity,
            "timing": timing,
        }

    return {
        "sequence_length": sequence_length,
        "agents_per_batch": batch_size,
        "hidden_size": hidden_size,
        "episode_start_rate": round(float(starts.float().mean().item()), 4),
        "variants": results,
    }


def parse_positive_list(value: str, name: str) -> list[int]:
    try:
        values = [int(part.strip()) for part in value.split(",") if part.strip()]
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"{name} must be comma-separated integers") from exc
    if not values or any(item <= 0 for item in values):
        raise argparse.ArgumentTypeError(f"{name} values must all be positive")
    return values


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sequence-lengths", default="8,16")
    parser.add_argument("--batch-sizes", default="8,16")
    parser.add_argument("--hidden-size", type=int, default=512)
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--repetitions", type=int, default=20)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--compile-mode", default="default",
                        choices=("default", "reduce-overhead", "max-autotune",
                                 "max-autotune-no-cudagraphs"))
    parser.add_argument("--seed", type=int, default=20261218)
    parser.add_argument("--tolerance", type=float, default=1e-5)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    if args.hidden_size <= 0 or args.warmup < 1 or args.repetitions < 3:
        parser.error("hidden-size must be positive, warmup >= 1, repetitions >= 3")
    if args.tolerance <= 0:
        parser.error("--tolerance must be positive")
    if args.device == "cuda" and not torch.cuda.is_available():
        parser.error("CUDA requested but unavailable")
    device = torch.device(args.device)
    torch.manual_seed(args.seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(args.seed)

    cases = []
    for batch_size in parse_positive_list(args.batch_sizes, "batch-sizes"):
        for sequence_length in parse_positive_list(args.sequence_lengths, "sequence-lengths"):
            cases.append(benchmark_case(
                sequence_length=sequence_length, batch_size=batch_size,
                hidden_size=args.hidden_size, device=device,
                warmup=args.warmup, repetitions=args.repetitions,
                seed=args.seed + sequence_length * 1009 + batch_size,
                compile_mode=args.compile_mode, tolerance=args.tolerance,
            ))

    report = {
        "benchmark": "ppo_recurrent_sequence_compile_comparison",
        "torch_version": torch.__version__,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "device": str(device),
        "cuda_device": torch.cuda.get_device_name(device) if device.type == "cuda" else None,
        "hidden_size": args.hidden_size,
        "warmup": args.warmup,
        "repetitions": args.repetitions,
        "compile_mode": args.compile_mode,
        "seed": args.seed,
        "cases": cases,
    }
    payload = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
