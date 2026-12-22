#!/usr/bin/env python3
"""Explicit offline audit of semantic feature scales and PPO gradient flow."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Mapping
import torch
from action_contract import ACTION_DIMS
from semantic_observation import (
    SEMANTIC_ENTITY_FEATURES, SEMANTIC_GLOBAL_FEATURES, SEMANTIC_ITEM_OFFSET,
    SEMANTIC_NUMERIC_DIM, SEMANTIC_STATE_CONTRACT_ID, semantic_item_state_tensors,
)

GLOBAL_FEATURE_NAMES = (
    "hp/100", "damage_taken/100", "alive", "wins/100", "losses/100",
    "gold/200", "level/10", "xp/10", "win_streak/10", "loss_streak/10",
    "gold_before_interest/200", "interest_if_resolved_now/5", "placement/8",
    "placement_valid", "opponent_present", "stage/7", "round/50",
    "active_composition_valid", "direction_valid", "pivot_candidate_valid",
    "opportunity_cost_available", "board_capacity/9", "bench_capacity/9",
    "actions_taken_this_round/10",
    *(f"board_move_age[{slot}]/10" for slot in range(28)),
    "planner_outputs_valid", "strategic_refresh_failed", "board_quality_score",
    "board_positional_score", "board_structural_score", "board_exposed_carries/9",
    "board_frontline_count/9", "board_isolated_frontline_count/9",
    "board_important_bench_units_unplayed/9", "board_frontline_lane_count/7",
    "board_exposed_main_carries/9", "board_fragile_frontline_count/9",
    "board_missing_frontline_count/9", "board_missing_backline_count/9",
    "board_active_trait_count/28", "board_strategic_fit_score",
    "board_unit_quality_score", "board_trait_coherence_score",
    "composition_target_level_available", "composition_target_level/10",
)
assert len(GLOBAL_FEATURE_NAMES) == SEMANTIC_GLOBAL_FEATURES == 72


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _feature_ranges():
    entity_start = SEMANTIC_GLOBAL_FEATURES
    board_end = entity_start + 28 * SEMANTIC_ENTITY_FEATURES
    bench_end = board_end + 9 * SEMANTIC_ENTITY_FEATURES
    cursor = SEMANTIC_ITEM_OFFSET
    result = {
        "global": (0, SEMANTIC_GLOBAL_FEATURES, False),
        "board_entities": (entity_start, board_end, True),
        "bench_entities": (board_end, bench_end, True),
        "shop_entities": (bench_end, SEMANTIC_ITEM_OFFSET, True),
    }
    for name, width in (
        ("item_components", 10), ("item_inventory", 9 * 17),
        ("item_recipes", 100 * 17), ("inventory_target_fit", 9 * 37),
        ("recipe_target_fit", 100 * 37), ("item_anvil_state", 3),
        ("item_anvil_options", 9 * 11),
    ):
        result[name] = (cursor, cursor + width, True)
        cursor += width
    if cursor != SEMANTIC_NUMERIC_DIM:
        raise AssertionError("semantic feature ranges do not cover the v9 carrier")
    return result


def _tensor_summary(value: torch.Tensor, unit_interval=False):
    flat = value.detach().to(device="cpu", dtype=torch.float64).reshape(-1)
    finite_mask = torch.isfinite(flat)
    finite = flat[finite_mask]
    total = int(flat.numel())
    if finite.numel() == 0:
        return {"count": total, "finite_count": 0, "non_finite_count": total,
                "min": None, "max": None, "mean": None, "std": None,
                "zero_fraction": None, "constant": False,
                "unit_interval_violation_count": None}
    minimum, maximum = float(finite.min()), float(finite.max())
    return {
        "count": total, "finite_count": int(finite.numel()),
        "non_finite_count": total - int(finite.numel()),
        "min": minimum, "max": maximum, "mean": float(finite.mean()),
        "std": float(finite.std(unbiased=False)),
        "zero_fraction": float((finite == 0).double().mean()),
        "constant": minimum == maximum,
        "unit_interval_violation_count": (
            int(((finite < 0.0) | (finite > 1.0)).sum()) if unit_interval else None
        ),
        "near_zero_fraction": float((finite.abs() <= 1e-6).double().mean()),
        "near_one_fraction": float(((finite - 1.0).abs() <= 1e-6).double().mean()),
    }


def analyze_semantic_features(numeric: torch.Tensor) -> dict:
    if not isinstance(numeric, torch.Tensor) or numeric.ndim != 2:
        raise ValueError("semantic numeric batch must be a rank-2 tensor")
    if numeric.dtype != torch.float32:
        raise TypeError("semantic numeric batch must preserve the native float32 dtype")
    if numeric.shape[1] != SEMANTIC_NUMERIC_DIM or numeric.shape[0] <= 0:
        raise ValueError(f"semantic numeric batch must have shape [batch, {SEMANTIC_NUMERIC_DIM}]")
    groups = {}
    for name, (start, end, unit_interval) in _feature_ranges().items():
        groups[name] = {
            "start": start, "end": end, "width": end - start,
            "summary": _tensor_summary(numeric[:, start:end], unit_interval),
        }
    globals_report = [
        {"index": index, "name": name, **_tensor_summary(numeric[:, index])}
        for index, name in enumerate(GLOBAL_FEATURE_NAMES)
    ]
    return {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "batch_size": int(numeric.shape[0]),
        "numeric_width": int(numeric.shape[1]),
        "groups": groups,
        "global_features": globals_report,
        "interpretation": {
            "global_unit_interval_enforced": False,
            "entity_and_item_unit_interval_checked": True,
            "zero_is_not_automatically_missing": True,
            "constant_features_require_coverage_review": True,
        },
    }


def _gradient_summary(gradient):
    if gradient is None:
        return {"present": False, "l2": 0.0, "mean_abs": 0.0, "zero_fraction": 1.0}
    values = gradient.detach().float()
    if not bool(torch.isfinite(values).all()):
        return {"present": True, "finite": False}
    return {
        "present": True,
        "finite": True,
        "l2": float(torch.linalg.vector_norm(values).cpu()),
        "mean_abs": float(values.abs().mean().cpu()),
        "zero_fraction": float((values == 0).float().mean().cpu()),
    }


def _input_gradient_groups(policy, gradient):
    kept = policy._semantic_numeric_keep_indices.detach().cpu().tolist()
    positions = {numeric_index: column for column, numeric_index in enumerate(kept)}
    ranges = {
        "global_economy_and_progression": range(0, 12),
        "global_match_and_temporal_context": range(12, 54),
        "global_board_quality_and_composition": range(54, 72),
        "board_entity_features": range(72, 72 + 28 * SEMANTIC_ENTITY_FEATURES),
        "bench_entity_features": range(72 + 28 * SEMANTIC_ENTITY_FEATURES,
                                       72 + 37 * SEMANTIC_ENTITY_FEATURES),
        "shop_entity_features": range(72 + 37 * SEMANTIC_ENTITY_FEATURES, SEMANTIC_ITEM_OFFSET),
    }
    result = {}
    for name, indices in ranges.items():
        columns = [positions[index] for index in indices if index in positions]
        result[name] = _gradient_summary(gradient[:, columns]) if columns else {
            "present": False, "reason": "no scalar columns in semantic encoder input"
        }
    result["derived_gold_above_interest_cap"] = _gradient_summary(gradient[:, -1:])
    return result


def run_gradient_probe(
    policy, observations, masks, semantic_state, actions, old_logprobs,
    advantages, returns, recurrent_state=None, episode_start=None,
    clip_coef=0.2, value_coefficient=0.5, entropy_coefficient=0.01,
):
    """One explicit PPO-style backward pass. No optimizer is created or stepped."""
    batch_size = int(observations.shape[0])
    if batch_size <= 0:
        raise ValueError("gradient probe batch must not be empty")
    for name, tensor in (("actions", actions), ("old_logprobs", old_logprobs),
                         ("advantages", advantages), ("returns", returns)):
        if not isinstance(tensor, torch.Tensor) or tensor.shape[0] != batch_size:
            raise ValueError(f"{name} must be a tensor aligned to the batch")
    if recurrent_state is None:
        recurrent_state = observations.new_zeros((batch_size, policy.recurrent_hidden_size))
    if episode_start is None:
        episode_start = torch.zeros(batch_size, dtype=torch.bool, device=observations.device)

    captures, handles = {}, []

    def capture_input(_module, args):
        activation = args[0]
        activation.retain_grad()
        captures["semantic_encoder_input"] = activation

    def capture_output(name):
        def hook(_module, _args, output):
            if isinstance(output, torch.Tensor) and output.requires_grad:
                output.retain_grad()
                captures[name] = output
        return hook

    handles.append(policy.semantic_encoder[0].register_forward_pre_hook(capture_input))
    handles.append(policy.semantic_encoder[0].register_forward_hook(
        capture_output("semantic_encoder_hidden")
    ))
    handles.append(policy.semantic_encoder[2].register_forward_hook(capture_output("semantic_residual")))
    handles.append(policy.fusion.register_forward_hook(capture_output("fusion_latent")))
    handles.append(policy.recurrent_cell.register_forward_hook(capture_output("recurrent_output")))
    was_training = policy.training
    policy.train()
    policy.zero_grad(set_to_none=True)
    try:
        new_logprobs, entropy, values = policy.evaluate_actions(
            observations, actions, masks, semantic_state=semantic_state,
            recurrent_state=recurrent_state, episode_start=episode_start,
        )
        old_logprobs = old_logprobs.reshape(batch_size).to(new_logprobs.device)
        advantages = advantages.reshape(batch_size).to(new_logprobs.device)
        returns = returns.reshape(batch_size).to(values.device)
        ratio = torch.exp(new_logprobs - old_logprobs)
        policy_loss = -torch.minimum(
            ratio * advantages,
            torch.clamp(ratio, 1.0 - clip_coef, 1.0 + clip_coef) * advantages,
        ).mean()
        value_loss = 0.5 * (values.reshape(batch_size) - returns).square().mean()
        entropy_mean = entropy.reshape(batch_size).mean()
        loss = policy_loss + value_coefficient * value_loss - entropy_coefficient * entropy_mean
        loss.backward()

        parameter_groups = {
            "semantic_encoder": ("semantic_encoder.",),
            "champion_embedding": ("semantic_id_embedding.",),
            "trait_embedding": ("semantic_trait_embedding.",),
            "gru": ("recurrent_cell.",),
            "fusion": ("fusion.",),
            "board_cnn": ("board_cnn.",),
            "item_and_candidate_heads": ("item_", "shop_head.", "sell_head."),
            "actor_heads": ("type_head.", "bench_head.", "board_source_head.", "board_move_target_head."),
            "critic": ("value_head.", "critic_mask_encoder."),
        }
        named_parameters = list(policy.named_parameters())
        parameter_report = {}
        for group, prefixes in parameter_groups.items():
            grads = [p.grad.detach() for name, p in named_parameters
                     if name.startswith(prefixes) and p.grad is not None]
            parameter_report[group] = (
                _gradient_summary(torch.cat([g.reshape(-1) for g in grads]))
                if grads else _gradient_summary(None)
            )
        input_gradient = captures["semantic_encoder_input"].grad
        return {
            "batch_size": batch_size,
            "loss": float(loss.detach().cpu()),
            "policy_loss": float(policy_loss.detach().cpu()),
            "value_loss": float(value_loss.detach().cpu()),
            "entropy_mean": float(entropy_mean.detach().cpu()),
            "parameter_gradient_groups": parameter_report,
            "activation_magnitude_groups": {
                name: _tensor_summary(value.detach()) for name, value in captures.items()
            },
            "semantic_encoder_input_gradient_groups": _input_gradient_groups(policy, input_gradient),
            "activation_gradient_groups": {
                name: _gradient_summary(value.grad)
                for name, value in captures.items() if name != "semantic_encoder_input"
            },
            "optimizer_step_performed": False,
            "weights_updated": False,
            "interpretation": (
                "Gradient presence is local trainability for this batch, not proof "
                "that a feature was learned or improves strategic decisions."
            ),
        }
    finally:
        for handle in handles:
            handle.remove()
        policy.train(was_training)


def _batch_tensor(batch: Mapping, name: str, dtype: torch.dtype) -> torch.Tensor:
    value = batch.get(name)
    if not isinstance(value, torch.Tensor):
        raise TypeError(f"batch field {name} must be a torch.Tensor")
    if value.dtype != dtype:
        raise TypeError(f"batch field {name} must have dtype {dtype}, received {value.dtype}")
    return value.detach().cpu()


def _load_inputs(checkpoint_path: Path, batch_path: Path):
    checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=False)
    batch = torch.load(batch_path, map_location="cpu", weights_only=False)
    if not isinstance(checkpoint, Mapping) or not isinstance(batch, Mapping):
        raise TypeError("checkpoint and batch artifacts must contain mappings")
    required_checkpoint = {"policy", "update", "semantic_state_contract"}
    if not required_checkpoint.issubset(checkpoint):
        raise ValueError(f"checkpoint is missing {sorted(required_checkpoint - set(checkpoint))}")
    contract = checkpoint["semantic_state_contract"].get("contract", {})
    if contract.get("contract_id") != SEMANTIC_STATE_CONTRACT_ID or contract.get("version") != 9:
        raise ValueError("checkpoint semantic-state contract is not v9")
    required_batch = {
        "observations", "numeric", "champion_ids", "masks", "actions",
        "old_logprobs", "advantages", "returns",
    }
    if not required_batch.issubset(batch):
        raise ValueError(f"batch is missing {sorted(required_batch - set(batch))}")
    numeric = _batch_tensor(batch, "numeric", torch.float32)
    champion_ids = _batch_tensor(batch, "champion_ids", torch.long)
    trait_ids = batch.get("trait_ids")
    if trait_ids is not None:
        if not isinstance(trait_ids, torch.Tensor) or trait_ids.dtype != torch.long:
            raise TypeError("batch field trait_ids must preserve int64 dtype")
        trait_ids = trait_ids.detach().cpu()
    masks = batch["masks"]
    if not isinstance(masks, Mapping):
        raise TypeError("batch field masks must be a mapping")
    batch = dict(batch)
    batch["masks"] = {
        name: _batch_tensor({"value": value}, "value", torch.bool)
        for name, value in masks.items()
    }
    semantic_state = {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": numeric,
        "champion_ids": champion_ids,
        "items": semantic_item_state_tensors(numeric, trait_ids),
    }
    return checkpoint, batch, semantic_state


def run_audit(checkpoint_path: Path, batch_path: Path, output_dir: Path):
    os.environ["TFT_GRU_COMPILE"] = "0"
    os.environ["TFT_GRU_SEQUENCE_COMPILE"] = "0"
    from policy import TFTPolicy
    checkpoint, batch, semantic_state = _load_inputs(checkpoint_path, batch_path)
    state_dict = checkpoint["policy"]
    recurrent_weight = state_dict.get("recurrent_cell.weight_ih")
    embedding_weight = state_dict.get("semantic_id_embedding.weight")
    if not isinstance(recurrent_weight, torch.Tensor) or not isinstance(embedding_weight, torch.Tensor):
        raise ValueError("checkpoint is missing recurrent or semantic embedding tensors")
    hidden_size = int(recurrent_weight.shape[1])
    if tuple(recurrent_weight.shape) != (3 * hidden_size, hidden_size):
        raise ValueError("checkpoint GRU tensor shape is invalid")
    policy = TFTPolicy(
        obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size,
        semantic_vocab_size=int(embedding_weight.shape[0]),
    )
    policy.load_state_dict(state_dict, strict=True)
    policy.eval()
    observations = _batch_tensor(batch, "observations", torch.float32)
    actions = _batch_tensor(batch, "actions", torch.long)
    old_logprobs = _batch_tensor(batch, "old_logprobs", torch.float32)
    advantages = _batch_tensor(batch, "advantages", torch.float32)
    returns = _batch_tensor(batch, "returns", torch.float32)
    recurrent_state = batch.get("recurrent_state")
    if recurrent_state is not None:
        recurrent_state = _batch_tensor(batch, "recurrent_state", torch.float32)
    episode_start = batch.get("episode_start")
    if episode_start is not None:
        episode_start = _batch_tensor(batch, "episode_start", torch.bool)
    features = analyze_semantic_features(semantic_state["numeric"])
    gradients = run_gradient_probe(
        policy, observations, batch["masks"], semantic_state, actions,
        old_logprobs, advantages, returns,
        recurrent_state, episode_start,
    )
    frequencies = {}
    for value in actions[:, 0].detach().cpu().tolist():
        key = str(int(value))
        frequencies[key] = frequencies.get(key, 0) + 1
    output_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "contract_id": "tft.ppo.semantic-feature-scale-audit.v1",
        "checkpoint": {
            "file": checkpoint_path.name, "sha256": _sha256(checkpoint_path),
            "update": int(checkpoint["update"]), "semantic_contract_version": 9,
        },
        "batch": {
            "file": batch_path.name, "sha256": _sha256(batch_path),
            "batch_size": int(observations.shape[0]),
            "action_type_frequencies": frequencies,
        },
        "features": features,
        "gradients": gradients,
        "limitations": [
            "A single batch cannot establish full training-dataset context coverage.",
            "Zero-valued features may be valid empty or unavailable-state encodings.",
            "Gradient magnitude is local sensitivity, not proof of learned strategic usefulness.",
            "No optimizer step, checkpoint mutation, or training telemetry was performed.",
        ],
    }
    json_path = output_dir / "semantic_feature_scale_audit.json"
    md_path = output_dir / "semantic_feature_scale_audit.md"
    json_path.write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    lines = [
        "# Semantic feature scale and gradient audit", "",
        f"- Checkpoint: {checkpoint_path.name} (update {checkpoint['update']})",
        f"- Checkpoint SHA-256: {report['checkpoint']['sha256']}",
        f"- Batch: {batch_path.name} ({observations.shape[0]} rows)",
        f"- Batch SHA-256: {report['batch']['sha256']}", "",
        "## Numeric feature groups", "",
        "| Group | Width | Min | Max | Std | Zero fraction | Non-finite | [0,1] violations |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in features["groups"].items():
        stats = group["summary"]
        lines.append(
            f"| {name} | {group['width']} | {stats['min']} | {stats['max']} | "
            f"{stats['std']} | {stats['zero_fraction']} | {stats['non_finite_count']} | "
            f"{stats['unit_interval_violation_count']} |"
        )
    lines += ["", "## Parameter gradient groups", "",
              "| Group | L2 | Mean abs | Zero fraction |", "|---|---:|---:|---:|"]
    for name, stats in gradients["parameter_gradient_groups"].items():
        lines.append(
            f"| {name} | {stats.get('l2')} | {stats.get('mean_abs')} | {stats.get('zero_fraction')} |"
        )
    lines += ["", "## Activation magnitude groups", "",
              "| Activation | Min | Max | Mean | Std |", "|---|---:|---:|---:|---:|"]
    for name, stats in gradients["activation_magnitude_groups"].items():
        lines.append(
            f"| {name} | {stats['min']} | {stats['max']} | {stats['mean']} | {stats['std']} |"
        )
    lines += ["", "## Activation gradient groups", "",
              "| Activation | L2 | Mean abs | Zero fraction |", "|---|---:|---:|---:|"]
    for name, stats in gradients["activation_gradient_groups"].items():
        lines.append(
            f"| {name} | {stats.get('l2')} | {stats.get('mean_abs')} | {stats.get('zero_fraction')} |"
        )
    lines += [
        "", "## Interpretation boundaries", "",
        "- Global features retain their individual v9 scales; they are not universally constrained to [0,1].",
        "- Entity and item blocks are checked against their normalized [0,1] contract.",
        "- Constant-zero features require context-coverage review; zero is not automatically missing.",
        "- Gradient presence is local trainability, not evidence of learned decision quality.",
        "- No optimizer step or checkpoint mutation is performed.",
    ]
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    report["output_files"] = [str(json_path), str(md_path)]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", required=True, type=Path)
    parser.add_argument("--batch", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    report = run_audit(args.checkpoint, args.batch, args.output_dir)
    print(json.dumps({
        "ok": True, "checkpoint_update": report["checkpoint"]["update"],
        "batch_size": report["batch"]["batch_size"], "outputs": report["output_files"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
