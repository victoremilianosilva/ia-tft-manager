"""Paired mixed-lobby evaluation with mirrored policy seats."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpp_lobby_env import CppTFTLobbyWrapper
from engine_contracts import ActionType
from policy import TFTPolicy
from action_contract import (
    build_action_mask_checkpoint_contract,
    build_critic_mask_input_checkpoint_contract,
    validate_action_mask_checkpoint_contract,
    validate_critic_mask_input_checkpoint_contract,
)
from reward_contract import (
    build_reward_checkpoint_contract,
    validate_reward_checkpoint_contract,
)
from semantic_observation import (
    build_semantic_state_checkpoint_contract,
    catalog_identity,
    build_semantic_batch,
    semantic_item_state_tensors,
    validate_semantic_batch_alignment,
    validate_semantic_state_checkpoint_contract,
    SEMANTIC_POLICY_STATE_KEYS,
    semantic_policy_state_keys,
)
from action_contract import ACTION_DIMS
from native_ppo_input import PackedActionMaskViews


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def repository_commit() -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT,
            check=True, capture_output=True, text=True,
        )
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return os.environ.get("GITHUB_SHA")


def validate_evaluation_checkpoint_contracts(payload: dict, catalog_map: dict) -> dict:
    """Fail closed on semantic checkpoint drift; legacy weights require explicit opt-in."""
    if not isinstance(payload, dict):
        raise TypeError("Checkpoint de avaliação deve ser um mapping.")

    status = {}
    action_contract = payload.get("action_mask_contract")
    if action_contract is None:
        allow_legacy = os.environ.get(
            "TFT_ALLOW_UNVERSIONED_ACTION_MASK_CHECKPOINT", ""
        ).strip().lower() in {"1", "true", "yes"}
        if not allow_legacy:
            raise ValueError(
                "Checkpoint sem Action/Mask Contract versionado. "
                "Para avaliação somente de pesos legados, defina "
                "TFT_ALLOW_UNVERSIONED_ACTION_MASK_CHECKPOINT=1."
            )
        status["action_mask"] = "unversioned_weights_only_opt_in"
    else:
        validate_action_mask_checkpoint_contract(action_contract)
        status["action_mask"] = "validated"

    state = payload.get("policy", payload)
    critic_mask_keys = {
        key for key in state if key.startswith("critic_mask_encoder.")
    }
    critic_mask_contract = payload.get("critic_mask_input_contract")
    if critic_mask_contract is None:
        if critic_mask_keys:
            raise ValueError(
                "Checkpoint contém pesos do Critic mask encoder sem critic_mask_input_contract."
            )
        status["critic_mask_input"] = "not_present"
    else:
        validate_critic_mask_input_checkpoint_contract(critic_mask_contract)
        if not critic_mask_keys:
            raise ValueError(
                "Checkpoint declara critic_mask_input_contract sem pesos do encoder."
            )
        status["critic_mask_input"] = "validated"

    reward_contract = payload.get("reward_contract")
    if reward_contract is None:
        allow_legacy = os.environ.get(
            "TFT_ALLOW_UNVERSIONED_REWARD_CHECKPOINT", ""
        ).strip().lower() in {"1", "true", "yes"}
        if not allow_legacy:
            raise ValueError(
                "Checkpoint sem Reward Contract versionado. "
                "Para avaliação somente de pesos legados, defina "
                "TFT_ALLOW_UNVERSIONED_REWARD_CHECKPOINT=1."
            )
        status["reward"] = "unversioned_weights_only_opt_in"
    else:
        validate_reward_checkpoint_contract(reward_contract)
        status["reward"] = "validated"

    semantic_keys = semantic_policy_state_keys(state)
    expected_keys = SEMANTIC_POLICY_STATE_KEYS
    if semantic_keys and semantic_keys != expected_keys:
        raise ValueError("Checkpoint contém um encoder semântico parcial.")
    semantic_contract = payload.get("semantic_state_contract")
    if semantic_contract is None:
        if semantic_keys:
            raise ValueError(
                "Checkpoint contém pesos semânticos sem semantic_state_contract."
            )
        raise ValueError(
            "Checkpoint sem semantic_state v6 não pode ser usado em avaliação/finetuning; "
            "execute o warm-start explícito e gere uma nova linhagem."
        )
    else:
        validate_semantic_state_checkpoint_contract(semantic_contract, catalog_map)
        if not semantic_keys:
            raise ValueError(
                "Checkpoint declara semantic_state_contract sem pesos do encoder semântico."
            )
        status["semantic_state"] = "validated"
    return status


def load_policy(checkpoint_path: Path, obs_dim: int, device, catalog_map: dict):
    payload = torch.load(checkpoint_path, map_location=device, weights_only=False)
    contract_status = validate_evaluation_checkpoint_contracts(payload, catalog_map)
    state = payload.get("policy", payload)
    policy = TFTPolicy(
        obs_dim, ACTION_DIMS,
        semantic_vocab_size=catalog_identity(catalog_map)["vocab_size"],
        require_semantic_state=True,
    ).to(device)
    policy.load_compatible_state_dict(state)
    policy.eval()
    return policy, contract_status


def mirrored_policy_variants(seed: int) -> tuple[list[str], list[str]]:
    """Build a deterministic, seed-rotated 4v4 seat schedule and its exact mirror."""
    seats = np.random.default_rng(int(seed)).permutation(8)
    tuned_seats = set(int(player_id) for player_id in seats[:4])
    first = [
        "finetuned" if player_id in tuned_seats else "original"
        for player_id in range(8)
    ]
    second = [
        "original" if variant == "finetuned" else "finetuned"
        for variant in first
    ]
    return first, second


def masks_sha256(packed_masks) -> str:
    views = PackedActionMaskViews(torch.as_tensor(packed_masks, dtype=torch.bool))
    payload = [
        {
            key: np.asarray(views[key][index].cpu().numpy(), dtype=np.uint8).tolist()
            for key in sorted(views)
        }
        for index in range(len(packed_masks))
    ]
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def extract_final_metrics(final_state, audit_snapshot=None):
    """Join terminal placement/HP with freshly recomputed audit board metrics."""
    if not isinstance(final_state, dict):
        return []
    finished = bool(final_state.get("finished", False))
    ranking = final_state.get("ranking", [])
    rank_by_id = {
        int(player_id): index + 1
        for index, player_id in enumerate(ranking or [])
    }
    audit_players = {}
    if isinstance(audit_snapshot, dict):
        audit_players = {
            int(item.get("player_id", -1)): item
            for item in (audit_snapshot.get("players", []) or [])
            if isinstance(item, dict)
        }
    metrics = []
    for player in final_state.get("players", []) or []:
        if not isinstance(player, dict):
            continue
        player_id = int(player.get("player_id", -1))
        audit_player = audit_players.get(player_id, {})
        placement = player.get("placement")
        if placement is None and finished:
            placement = rank_by_id.get(player_id)
        metric = {
            "player_id": player_id,
            "placement": int(placement) if placement is not None else None,
            "top4": bool(int(placement) <= 4) if placement is not None else None,
            "hp": float(player["hp"]) if player.get("hp") is not None else None,
            "gold": float(player["gold"]) if player.get("gold") is not None else None,
            "level": float(player["level"]) if player.get("level") is not None else None,
        }
        # PlayerInfo's cached board scores may be stale. The audit snapshot
        # recomputes BoardEvaluation from the actual terminal board.
        for key in (
            "board_power", "board_quality_score", "board_positional_score",
            "board_structural_score", "board_exposed_carries",
            "board_frontline_count", "board_isolated_frontline_count",
            "board_important_bench_units_unplayed",
        ):
            value = audit_player.get(key, player.get(key))
            metric[key] = float(value) if value is not None else None
        metrics.append(metric)
    return metrics


def _metric_delta(original, tuned, key):
    a, b = original.get(key), tuned.get(key)
    if a is None or b is None:
        return None
    return round(float(b) - float(a), 6)


def compare_final_metrics(original_metrics, tuned_metrics):
    original = {int(item["player_id"]): item for item in original_metrics}
    tuned = {int(item["player_id"]): item for item in tuned_metrics}
    result = []
    for player_id in sorted(set(original) & set(tuned)):
        a, b = original[player_id], tuned[player_id]
        row = {"player_id": player_id}
        for key in (
            "placement", "hp", "gold", "level", "board_power",
            "board_quality_score", "board_positional_score", "board_structural_score",
        ):
            row[f"original_{key}"] = a.get(key)
            row[f"finetuned_{key}"] = b.get(key)
            row[f"{key}_delta"] = _metric_delta(a, b, key)
        row["original_top4"] = a.get("top4")
        row["finetuned_top4"] = b.get("top4")
        if a.get("top4") is not None and b.get("top4") is not None:
            row["top4_delta"] = int(bool(b["top4"])) - int(bool(a["top4"]))
        else:
            row["top4_delta"] = None
        result.append(row)
    return result


def run_match(policies_by_player, policy_variants, seed: int, max_steps: int, device, catalog_map):
    """Run one 4-vs-4 lobby. Policy assignment is mirrored in the paired run."""
    if len(policies_by_player) != 8 or len(policy_variants) != 8:
        raise ValueError("A lobby requires exactly eight player policies and variants.")
    env = CppTFTLobbyWrapper(seed=seed)
    try:
        obs = env.reset(seed=seed)
        initial_observation_sha256 = hashlib.sha256(
            np.asarray(obs, dtype=np.float32).tobytes()
        ).hexdigest()
        initial_masks_sha256 = None
        totals = np.zeros(8, dtype=np.float64)
        actions = [Counter() for _ in range(8)]
        final_info = None
        for step in range(max_steps):
            packed_masks = env.get_packed_action_masks_for_training()
            packed_mask_tensor = torch.as_tensor(
                packed_masks, dtype=torch.bool, device=device
            )
            if step == 0:
                initial_masks_sha256 = masks_sha256(packed_masks)
            snapshot = env.get_snapshot_metadata()
            native = snapshot.get("native_state_snapshot") if isinstance(snapshot, dict) else None
            native_players = native.get("players") if isinstance(native, dict) else None
            if not isinstance(native_players, list) or len(native_players) != 8:
                raise RuntimeError("Paired evaluation requires all eight native semantic player snapshots.")
            metadata_rows = []
            for player_id, native_player in enumerate(native_players):
                strategic = native_player.get("strategic_state") if isinstance(native_player, dict) else None
                player_sequence = strategic.get("player_decision_sequence") if isinstance(strategic, dict) else None
                if isinstance(player_sequence, bool) or not isinstance(player_sequence, int) or player_sequence < 0:
                    raise RuntimeError(f"Missing native decision sequence for paired-evaluation player {player_id}.")
                metadata_rows.append({
                    "engine_instance_id": snapshot.get("engine_instance_id"),
                    "episode_id": snapshot.get("episode_id"),
                    "decision_sequence": snapshot.get("decision_sequence"),
                    "player_decision_sequence": player_sequence,
                    "player_id": player_id,
                    "lobby_index": 0,
                    "stage": snapshot.get("stage"),
                    "round": snapshot.get("round"),
                    "native_state_contract_id": native.get("contract_id"),
                    "native_state_contract_version": native.get("contract_version"),
                    "native_state_producer": native.get("producer"),
                    "native_state_source_namespace": native.get("source_namespace"),
                    "native_player_state": native_player,
                })
            semantic_batch = build_semantic_batch(metadata_rows, catalog_map)
            semantic_contract = build_semantic_state_checkpoint_contract(catalog_map)
            for metadata, semantic_hash, semantic_identity in zip(
                metadata_rows, semantic_batch["hashes"], semantic_batch["identities"]
            ):
                metadata["semantic_identity"] = semantic_identity
                metadata["semantic_projection_hash"] = semantic_hash
                metadata["semantic_projection_contract_id"] = (
                    semantic_contract["contract"]["contract_id"]
                )
                metadata["semantic_projection_contract_hash"] = semantic_contract["sha256"]
            validate_semantic_batch_alignment(
                semantic_batch, metadata_rows, semantic_contract, catalog_map
            )
            semantic_numeric = torch.as_tensor(
                semantic_batch["numeric"], dtype=torch.float32, device=device
            )
            semantic_champion_ids = torch.as_tensor(
                semantic_batch["champion_ids"], dtype=torch.long, device=device
            )
            action_array = np.zeros((8, len(ACTION_DIMS)), dtype=np.int64)
            # Batch the four agents controlled by each policy.
            policy_groups = {}
            for player_id, policy in enumerate(policies_by_player):
                policy_groups.setdefault(id(policy), (policy, []))[1].append(player_id)
            for policy, player_ids in policy_groups.values():
                row_indices = torch.as_tensor(player_ids, dtype=torch.long, device=device)
                mask_subset = PackedActionMaskViews(
                    packed_mask_tensor.index_select(0, row_indices)
                )
                obs_subset = torch.as_tensor(
                    obs[player_ids], dtype=torch.float32, device=device
                )
                semantic_numeric_subset = semantic_numeric.index_select(0, row_indices)
                semantic_state_subset = {
                    "numeric": semantic_numeric_subset,
                    "items": semantic_item_state_tensors(semantic_numeric_subset),
                    "champion_ids": semantic_champion_ids.index_select(0, row_indices),
                    "identities": [semantic_batch["identities"][i] for i in player_ids],
                    "hashes": [semantic_batch["hashes"][i] for i in player_ids],
                    "contract_id": semantic_batch["contract_id"],
                    "contract_hash": semantic_batch["contract_hash"],
                }
                with torch.no_grad():
                    selected, _, _, _ = policy.get_action_and_value(
                        obs_subset, masks=mask_subset, deterministic=True,
                        semantic_state=semantic_state_subset,
                    )
                action_array[player_ids] = selected.cpu().numpy()
            for player_id, row in enumerate(action_array):
                actions[player_id][ActionType(int(row[0])).name] += 1
            obs, rewards, done, info = env.step(action_array)
            totals += np.asarray(rewards, dtype=np.float64)
            if done:
                final_info = env.get_public_state()
                final_audit = env.get_audit_snapshot()
                final_metrics = extract_final_metrics(final_info, final_audit)
                for metric in final_metrics:
                    metric["policy_variant"] = policy_variants[metric["player_id"]]
                return {
                    "seed": seed, "steps": step + 1, "completed": True,
                    "policy_variants": list(policy_variants),
                    "initial_observation_sha256": initial_observation_sha256,
                    "initial_masks_sha256": initial_masks_sha256,
                    "total_rewards": totals.tolist(),
                    "action_counts": [dict(counter) for counter in actions],
                    "final_metrics": final_metrics,
                }
        final_info = env.get_public_state()
        final_audit = env.get_audit_snapshot()
        final_metrics = extract_final_metrics(final_info, final_audit)
        for metric in final_metrics:
            metric["policy_variant"] = policy_variants[metric["player_id"]]
        return {
            "seed": seed, "steps": max_steps, "completed": False,
            "policy_variants": list(policy_variants),
            "initial_observation_sha256": initial_observation_sha256,
            "initial_masks_sha256": initial_masks_sha256,
            "total_rewards": totals.tolist(),
            "action_counts": [dict(counter) for counter in actions],
            "final_metrics": final_metrics,
        }
    finally:
        env.close()


def aggregate_mirrored_runs(run_a, run_b, provenance):
    """Pair each seat's original and tuned result across mirrored 4-vs-4 lobbies."""
    original_metrics, tuned_metrics = {}, {}
    original_rewards, tuned_rewards = {}, {}
    original_actions, tuned_actions = {}, {}
    for run in (run_a, run_b):
        for player_id, variant in enumerate(run["policy_variants"]):
            metric = next(
                (item for item in run.get("final_metrics", [])
                 if int(item["player_id"]) == player_id),
                None,
            )
            if metric is not None:
                if variant == "original":
                    original_metrics[player_id] = {k: v for k, v in metric.items() if k != "policy_variant"}
                else:
                    tuned_metrics[player_id] = {k: v for k, v in metric.items() if k != "policy_variant"}
            if variant == "original":
                original_rewards[player_id] = float(run["total_rewards"][player_id])
                original_actions[player_id] = run["action_counts"][player_id]
            else:
                tuned_rewards[player_id] = float(run["total_rewards"][player_id])
                tuned_actions[player_id] = run["action_counts"][player_id]

    original_ids = sorted(original_rewards)
    tuned_ids = sorted(tuned_rewards)
    paired_reward_deltas = [
        tuned_rewards[player_id] - original_rewards[player_id]
        for player_id in sorted(set(original_rewards) & set(tuned_rewards))
    ]
    mean_reward_delta = (
        sum(paired_reward_deltas) / len(paired_reward_deltas)
        if paired_reward_deltas else 0.0
    )
    same_initial_observation = (
        run_a["initial_observation_sha256"] == run_b["initial_observation_sha256"]
    )
    same_initial_masks = (
        run_a["initial_masks_sha256"] == run_b["initial_masks_sha256"]
    )
    original_metric_list = [original_metrics[i] for i in sorted(original_metrics)]
    tuned_metric_list = [tuned_metrics[i] for i in sorted(tuned_metrics)]
    return {
        "seed": run_a["seed"],
        "both_completed": bool(run_a["completed"] and run_b["completed"]),
        "same_initial_observation": same_initial_observation,
        "same_initial_masks": same_initial_masks,
        "same_initial_state": bool(same_initial_observation and same_initial_masks),
        "mean_reward_delta": round(mean_reward_delta, 6),
        "reward_deltas_per_player_seat": {
            str(player_id): round(tuned_rewards[player_id] - original_rewards[player_id], 6)
            for player_id in sorted(set(original_rewards) & set(tuned_rewards))
        },
        "original": {
            "total_rewards": [original_rewards[i] for i in original_ids],
            "action_counts": [original_actions[i] for i in original_ids],
            "final_metrics": original_metric_list,
            "mean_reward": (
                sum(original_rewards.values()) / len(original_rewards)
                if original_rewards else None
            ),
        },
        "finetuned": {
            "total_rewards": [tuned_rewards[i] for i in tuned_ids],
            "action_counts": [tuned_actions[i] for i in tuned_ids],
            "final_metrics": tuned_metric_list,
            "mean_reward": (
                sum(tuned_rewards.values()) / len(tuned_rewards)
                if tuned_rewards else None
            ),
        },
        "final_player_deltas": compare_final_metrics(
            original_metric_list, tuned_metric_list
        ),
        "mirror_runs": [
            {
                "completed": bool(run["completed"]),
                "steps": int(run["steps"]),
                "initial_observation_sha256": run["initial_observation_sha256"],
                "initial_masks_sha256": run["initial_masks_sha256"],
                "policy_variants": run["policy_variants"],
            }
            for run in (run_a, run_b)
        ],
        "provenance": provenance,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", required=True)
    parser.add_argument("--finetuned", required=True)
    parser.add_argument("--seeds", default="20261105,20261106,20261107,20261108")
    parser.add_argument("--max-steps", type=int, default=2500)
    parser.add_argument("--output", required=True, help="JSONL de saída dentro do diretório da execução")
    args = parser.parse_args()
    original_path = Path(args.original).expanduser().resolve()
    tuned_path = Path(args.finetuned).expanduser().resolve()
    if not original_path.is_file() or not tuned_path.is_file():
        raise FileNotFoundError("Os dois checkpoints precisam existir.")
    seeds = [int(value.strip()) for value in args.seeds.split(",") if value.strip()]
    if not seeds or args.max_steps <= 0:
        parser.error("Informe ao menos uma seed e max-steps positivo.")

    device = torch.device("cpu")
    probe = CppTFTLobbyWrapper(seed=seeds[0])
    try:
        initial = probe.reset(seed=seeds[0])
        obs_dim = int(initial.shape[-1])
        catalog_map = probe.get_champion_id_map()
    finally:
        probe.close()
    original, original_contract_status = load_policy(
        original_path, obs_dim, device, catalog_map
    )
    tuned, tuned_contract_status = load_policy(
        tuned_path, obs_dim, device, catalog_map
    )
    semantic_contract = build_semantic_state_checkpoint_contract(catalog_map)
    action_mask_contract = build_action_mask_checkpoint_contract()
    critic_mask_contract = build_critic_mask_input_checkpoint_contract()
    reward_contract = build_reward_checkpoint_contract()
    provenance = {
        "repository_commit": repository_commit(),
        "original_checkpoint_sha256": file_sha256(original_path),
        "finetuned_checkpoint_sha256": file_sha256(tuned_path),
        "reward_model_source_sha256": file_sha256(
            ROOT / "cpp" / "include" / "reward" / "RewardModel.hpp"
        ),
        "engine_source_sha256": file_sha256(
            ROOT / "cpp" / "src" / "lobby" / "TftEngine.cpp"
        ),
        "action_mask_source_sha256": file_sha256(
            ROOT / "cpp" / "src" / "decision" / "ActionMaskEngine.cpp"
        ),
        "policy_source_sha256": file_sha256(ROOT / "policy.py"),
        "observation_dim": obs_dim,
        "action_dims": ACTION_DIMS,
        "evaluation_mode": "mixed_4v4_seed_rotated_mirrored_seats",
        "checkpoint_contract_validation": {
            "original": original_contract_status,
            "finetuned": tuned_contract_status,
        },
        "action_mask_contract": action_mask_contract,
        "critic_mask_input_contract": critic_mask_contract,
        "reward_contract": reward_contract,
        "semantic_state_contract": {
            "contract_id": semantic_contract["contract"]["contract_id"],
            "version": semantic_contract["contract"]["version"],
            "sha256": semantic_contract["sha256"],
        },
    }

    output = Path(args.output)
    if output.exists():
        raise FileExistsError(
            f"O JSONL de saída já existe e não será sobrescrito: {output}"
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as stream:
        for seed in seeds:
            # Rotate the four candidate seats by seed, then run the exact complement.
            variants_a, variants_b = mirrored_policy_variants(seed)
            policies_a = [tuned if variant == "finetuned" else original for variant in variants_a]
            run_a = run_match(policies_a, variants_a, seed, args.max_steps, device, catalog_map)

            policies_b = [original if variant == "original" else tuned for variant in variants_b]
            run_b = run_match(policies_b, variants_b, seed, args.max_steps, device, catalog_map)

            row = aggregate_mirrored_runs(run_a, run_b, provenance)
            if not row["same_initial_state"]:
                raise RuntimeError(
                    f"Seed {seed}: observação inicial ou máscaras iniciais divergiram "
                    "entre as lobbies espelhadas; comparação pareada inválida."
                )
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
            stream.flush()
            print(
                f"seed={seed} completed={row['both_completed']} "
                f"mean_reward_delta={row['mean_reward_delta']:+.5f} "
                f"paired_seats={len(row['final_player_deltas'])}"
            )


if __name__ == "__main__":
    main()
