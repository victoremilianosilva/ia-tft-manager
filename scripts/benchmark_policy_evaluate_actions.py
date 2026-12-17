"""Isolated forward+backward benchmark for recurrent PPO action replay.

Run from the repository root with:
    python scripts/benchmark_policy_evaluate_actions.py
"""
import argparse
import json
import os
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))
os.environ.setdefault("TFT_GRU_COMPILE", "0")

import torch

from action_contract import ACTION_DIMS, MASK_SHAPES
from policy import TFTPolicy
from semantic_fixtures import semantic_policy_state


def _sequence_semantic_state(agents, time_steps, device):
    base = semantic_policy_state(agents)
    return {
        "contract_id": base["contract_id"],
        "numeric": base["numeric"].unsqueeze(0).expand(time_steps, -1, -1).contiguous().to(device),
        "champion_ids": base["champion_ids"].unsqueeze(0).expand(time_steps, -1, -1).contiguous().to(device),
        "items": {
            name: value.unsqueeze(0).expand(time_steps, *value.shape).contiguous().to(device)
            for name, value in base["items"].items()
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time-steps", type=int, default=8)
    parser.add_argument("--agents", type=int, default=8)
    parser.add_argument("--warmup", type=int, default=10)
    parser.add_argument("--iterations", type=int, default=50)
    parser.add_argument("--device", default="cpu")
    args = parser.parse_args()

    if args.time_steps < 1 or args.agents < 1 or args.warmup < 0 or args.iterations < 1:
        parser.error("time-steps/agents/iterations must be positive and warmup non-negative")
    device = torch.device(args.device)
    torch.manual_seed(20261217)

    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32).to(device).eval()
    observations = torch.zeros(args.time_steps, args.agents, 1, device=device)
    semantic = _sequence_semantic_state(args.agents, args.time_steps, device)
    masks = {
        name: torch.ones((args.time_steps, args.agents, *shape), dtype=torch.bool, device=device)
        for name, shape in MASK_SHAPES.items()
    }
    masks["type_mask"].zero_()
    masks["type_mask"][..., 6] = True
    actions = torch.zeros(args.time_steps, args.agents, 6, dtype=torch.long, device=device)
    actions[..., 0] = 6
    episode_start = torch.zeros(args.time_steps, args.agents, dtype=torch.bool, device=device)

    def measure():
        policy.zero_grad(set_to_none=True)
        initial_state = torch.zeros(
            args.agents, policy.recurrent_hidden_size, device=device, requires_grad=True
        )
        logprobs, entropy, values, final_state = policy.evaluate_actions(
            observations, actions, masks,
            semantic_state=semantic,
            recurrent_state=initial_state,
            episode_start=episode_start,
            return_recurrent_state=True,
        )
        loss = logprobs.mean() + entropy.mean() + values.mean() + final_state.mean()
        loss.backward()

    def synchronize():
        if device.type == "cuda":
            torch.cuda.synchronize(device)

    for _ in range(args.warmup):
        measure()
    synchronize()

    samples_ms = []
    for _ in range(args.iterations):
        synchronize()
        started = time.perf_counter()
        measure()
        synchronize()
        samples_ms.append((time.perf_counter() - started) * 1000.0)

    print(json.dumps({
        "benchmark": "policy.evaluate_actions.forward_backward",
        "torch_version": torch.__version__,
        "device": str(device),
        "time_steps": args.time_steps,
        "agents": args.agents,
        "warmup": args.warmup,
        "iterations": args.iterations,
        "median_ms": statistics.median(samples_ms),
        "mean_ms": statistics.mean(samples_ms),
        "min_ms": min(samples_ms),
        "max_ms": max(samples_ms),
    }, indent=2))


if __name__ == "__main__":
    main()
