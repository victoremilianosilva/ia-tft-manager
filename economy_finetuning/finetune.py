"""Standalone PPO economic fine-tuning. Does not modify or instantiate Trainer."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import subprocess
from datetime import datetime
import random
import sys
from pathlib import Path

import numpy as np
import torch
import torch.optim as optim
from torch.utils.tensorboard import SummaryWriter

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpp_lobby_env import CppTFTLobbyWrapper, _NativeLobbyBatchManager
from vector_lobby_env import LobbyVectorEnv
from native_ppo_input import (
    NativePPOInputBatch,
    build_native_rollout_transition_metadata,
)
from engine_contracts import ActionType, PLAYERS_PER_LOBBY
from policy import TFTPolicy
from action_contract import ACTION_DIMS
from ppo import PPOTrainer
from rollout import RolloutBuffer
from economy_finetuning.scenario_generator import SCENARIOS, scenario_match_matrix
from economy_finetuning.chain_manager import check_scenario, record_training
from semantic_observation import catalog_identity, build_semantic_state_checkpoint_contract

def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _repository_commit() -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT,
            check=True, capture_output=True, text=True,
        )
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return os.environ.get("GITHUB_SHA")


def _display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        return path.name


def _load_checkpoint(path: Path, obs_dim: int, device: torch.device, catalog_map: dict):
    checkpoint = torch.load(path, map_location=device, weights_only=False)
    from economy_finetuning.paired_evaluator import validate_evaluation_checkpoint_contracts
    validate_evaluation_checkpoint_contracts(checkpoint, catalog_map)
    state = checkpoint.get("policy")
    if not isinstance(state, dict) or not state:
        raise ValueError("Checkpoint de fine-tuning deve conter policy no formato nativo atual.")
    policy = TFTPolicy(
        obs_dim, ACTION_DIMS,
        semantic_vocab_size=catalog_identity(catalog_map)["vocab_size"],
    ).to(device)
    policy.load_state_dict(state, strict=True)
    return checkpoint, policy


def _type_probabilities(policy, observations, masks, semantic_state):
    with torch.no_grad():
        features = policy.encode(observations, semantic_state=semantic_state)
        logits = policy.type_head(features)
        logits = policy._mask_logits(logits, masks["type_mask"])
        return torch.softmax(logits, dim=-1).cpu().numpy()


def _freeze_non_target_heads(policy, trainable_heads):
    allowed = tuple(f"{name}." for name in trainable_heads)
    valid_heads = {
        "type_head", "value_head", "sell_head", "bench_head",
        "bench_to_board_head", "board_source_head", "board_move_target_head",
    }
    unknown = set(trainable_heads) - valid_heads
    if unknown:
        raise ValueError(f"Cabeças de fine-tuning desconhecidas: {sorted(unknown)}")
    for parameter in policy.parameters():
        parameter.requires_grad = False
    for name, parameter in policy.named_parameters():
        if name.startswith(allowed):
            parameter.requires_grad = True
    trainable = [name for name, p in policy.named_parameters() if p.requires_grad]
    if not trainable:
        raise RuntimeError("Nenhum parâmetro ficou habilitado para fine-tuning.")
    return trainable


@torch.no_grad()
def _project_trainable_heads_to_reference(policy, reference_policy, max_relative_drift: float):
    """Keep only the scenario-enabled PPO heads inside a small L2 trust region."""
    if max_relative_drift <= 0:
        raise ValueError("max_relative_drift deve ser > 0")
    candidate = dict(policy.named_parameters())
    reference = dict(reference_policy.named_parameters())
    names = [name for name, parameter in candidate.items() if parameter.requires_grad]
    delta_sq = torch.zeros((), device=next(policy.parameters()).device)
    reference_sq = torch.zeros_like(delta_sq)
    for name in names:
        delta_sq += (candidate[name] - reference[name]).pow(2).sum()
        reference_sq += reference[name].pow(2).sum()
    delta_norm = torch.sqrt(delta_sq)
    reference_norm = torch.sqrt(reference_sq).clamp_min(1.0)
    allowed = max_relative_drift * reference_norm
    if delta_norm > allowed:
        scale = allowed / delta_norm.clamp_min(1e-12)
        for name in names:
            candidate[name].copy_(
                reference[name] + scale * (candidate[name] - reference[name])
            )
    return float(delta_norm.item()), float(allowed.item())


def _write_jsonl(path: Path, row: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


def run(args):
    selected_scenario = next(
        (item for item in SCENARIOS if item.scenario_id == args.scenario), None
    )
    if selected_scenario is None or not selected_scenario.trainable:
        raise ValueError(
            f"Cenário não treinável ou inexistente: {args.scenario}. "
            "Escolha um ID marcado como TREINÁVEL em SCENARIOS.md."
        )
    selected_scenario_index = SCENARIOS.index(selected_scenario)
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if args.device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda solicitado, mas CUDA não está disponível.")
    device_name = "cuda" if args.device == "cuda" or (args.device == "auto" and torch.cuda.is_available()) else "cpu"
    device = torch.device(device_name)
    checkpoint_path = Path(args.checkpoint).expanduser().resolve()
    checkpoint_path = check_scenario(args.scenario, checkpoint_path)
    if not checkpoint_path.is_file():
        raise FileNotFoundError(f"Checkpoint original não encontrado: {checkpoint_path}")

    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = (
        Path(args.run_dir).expanduser().resolve()
        if args.run_dir else ROOT / "economy_finetuning" / "runs" / f"run_{run_id}"
    )
    output = (
        Path(args.output).expanduser().resolve()
        if args.output else ROOT / "economy_finetuning" / "checkpoints" / f"economy_ft_{run_id}.pt"
    )
    if output.exists():
        raise FileExistsError(
            f"O checkpoint de saída já existe e não será sobrescrito: {output}"
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    logs_dir = run_dir / "logs"
    reports_dir = run_dir / "reports"
    existing_logs = [
        logs_dir / "decision_trace.jsonl",
        logs_dir / "scenario_results.jsonl",
        logs_dir / "training_metrics.jsonl",
    ]
    if any(path.exists() for path in existing_logs):
        raise FileExistsError(
            f"A execução já contém JSONL e não será misturada: {run_dir}. "
            "Escolha outro --run-dir."
        )
    logs_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    item_catalog = ROOT / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(1, args.seed, "", str(item_catalog))
    env = LobbyVectorEnv(
        [lambda: CppTFTLobbyWrapper(
            seed=args.seed,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(0),
        )],
        batch_manager=manager,
    )
    writer = None
    try:
        env.reset(seed=args.seed, return_observations=False)
        catalog_map = env.envs[0].get_champion_id_map()
        semantic_contract = build_semantic_state_checkpoint_contract(catalog_map)
        initial_payload = env.native_ppo_input(catalog_map, semantic_contract["sha256"])
        if initial_payload is None:
            raise RuntimeError("Native PPO input indisponível após o reset agregado.")
        current_input = NativePPOInputBatch.from_native_payload(initial_payload, device)
        obs_dim = int(current_input.observations.shape[-1])
        original_checkpoint, policy = _load_checkpoint(
            checkpoint_path, obs_dim, device, catalog_map
        )
        original_policy = copy.deepcopy(policy).eval()
        trainable_names = _freeze_non_target_heads(policy, selected_scenario.trainable_heads)
        optimizer = optim.Adam(
            [parameter for parameter in policy.parameters() if parameter.requires_grad],
            lr=args.learning_rate,
            eps=1e-5,
        )
        writer = SummaryWriter(str(run_dir / "tensorboard"))
        ppo = PPOTrainer(
            policy, optimizer, writer, clip_coef=args.clip_coef,
            ent_coef=args.entropy_coef, vf_coef=0.5,
            max_grad_norm=0.25, target_kl=args.target_kl,
        )

        repository_commit = _repository_commit()
        config_path = Path(args.config).expanduser().resolve()
        source_files = {
            "trainer_source_sha256": ROOT / "trainer.py",
            "policy_source_sha256": ROOT / "policy.py",
            "ppo_source_sha256": ROOT / "ppo.py",
            "rollout_source_sha256": ROOT / "rollout.py",
            "engine_source_sha256": ROOT / "cpp" / "src" / "lobby" / "TftEngine.cpp",
            "action_mask_source_sha256": ROOT / "cpp" / "src" / "decision" / "ActionMaskEngine.cpp",
            "reward_model_source_sha256": ROOT / "cpp" / "include" / "reward" / "RewardModel.hpp",
            "board_evaluation_source_sha256": ROOT / "cpp" / "include" / "strategy" / "BoardEvaluation.hpp",
            "unit_combat_classifier_source_sha256": ROOT / "cpp" / "include" / "strategy" / "UnitCombatClassifier.hpp",
            "scenario_generator_source_sha256": ROOT / "economy_finetuning" / "scenario_generator.py",
            "chain_manager_source_sha256": ROOT / "economy_finetuning" / "chain_manager.py",
        }
        metadata = {
            "checkpoint": _display_path(checkpoint_path),
            "checkpoint_sha256": _sha256(checkpoint_path),
            "repository_commit": repository_commit,
            "engine_commit": repository_commit,
            "training_script_sha256": _sha256(Path(__file__)),
            "config_sha256": _sha256(config_path) if config_path.is_file() else None,
            **{
                key: _sha256(path) if path.is_file() else None
                for key, path in source_files.items()
            },
            "ppo_parameters": {
                "updates": args.updates,
                "rollout_steps": args.rollout_steps,
                "batch_size": args.batch_size,
                "ppo_epochs": args.ppo_epochs,
                "learning_rate": args.learning_rate,
                "clip_coef": args.clip_coef,
                "target_kl": args.target_kl,
                "entropy_coef": args.entropy_coef,
                "max_type_head_drift": args.max_type_head_drift,
                "min_scenario_transitions": args.min_scenario_transitions,
                "device": str(device),
            },
            "observation_dim": obs_dim,
            "action_dims": ACTION_DIMS,
            "trainable_parameters": trainable_names,
            "seed": args.seed,
            "learning_rate": args.learning_rate,
            "clip_coef": args.clip_coef,
            "target_kl": args.target_kl,
            "updates": args.updates,
            "rollout_steps": args.rollout_steps,
            "scenario_catalog": [item.to_dict() for item in SCENARIOS],
            "selected_scenario": selected_scenario.scenario_id,
            "selected_trainable_heads": list(selected_scenario.trainable_heads),
            "state_initialization": "natural_native_simulation_state_mining",
            "state_injection_available": False,
        }
        (reports_dir / "experiment_config.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"Cenário selecionado para este experimento: {selected_scenario.scenario_id}")
        print(f"Objetivo: {selected_scenario.objective}")
        print("Cabeças liberadas: " + ", ".join(selected_scenario.trainable_heads))
        print("Os demais cenários serão apenas monitorados; não receberão shaping neste treino.")

        total_matches = {scenario.scenario_id: 0 for scenario in SCENARIOS}
        action_counts = {scenario.scenario_id: {} for scenario in SCENARIOS}
        decision_path = logs_dir / "decision_trace.jsonl"
        scenario_path = logs_dir / "scenario_results.jsonl"
        update_path = logs_dir / "training_metrics.jsonl"
        last_done = np.zeros(PLAYERS_PER_LOBBY, dtype=np.float32)
        global_step = 0
        optimizer_steps_total = 0
        selected_scenario_transitions_total = 0

        for update in range(1, args.updates + 1):
            rollout = RolloutBuffer(
                args.rollout_steps, PLAYERS_PER_LOBBY, obs_dim, 6, device,
            )
            matched_transitions = 0
            episode_reward = np.zeros(PLAYERS_PER_LOBBY, dtype=np.float64)

            for step in range(args.rollout_steps):
                ppo_input = current_input
                obs_tensor = ppo_input.observations
                masks = ppo_input.masks
                semantic_state = ppo_input.semantic_state
                with torch.no_grad():
                    actions, logprobs, _, values = policy.get_action_and_value(
                        obs_tensor, masks=masks, deterministic=False,
                        semantic_state=semantic_state,
                    )
                    reference_actions, _, _, _ = original_policy.get_action_and_value(
                        obs_tensor, masks=masks, deterministic=True,
                        semantic_state=semantic_state,
                    )
                    candidate_greedy_actions, _, _, _ = policy.get_action_and_value(
                        obs_tensor, masks=masks, deterministic=True,
                        semantic_state=semantic_state,
                    )
                action_array = np.ascontiguousarray(actions.detach().cpu().numpy(), dtype=np.int64)
                action_batch = np.ascontiguousarray(action_array.reshape(1, PLAYERS_PER_LOBBY, 6))
                reference_array = reference_actions.cpu().numpy().astype(np.int64)
                candidate_greedy_array = candidate_greedy_actions.cpu().numpy().astype(np.int64)
                candidate_type_probs = _type_probabilities(policy, obs_tensor, masks, semantic_state)
                reference_type_probs = _type_probabilities(original_policy, obs_tensor, masks, semantic_state)

                scenario_features, scenario_matches = scenario_match_matrix(semantic_state)
                scenario_log_payload = torch.cat(
                    (
                        scenario_features,
                        scenario_matches.T.to(dtype=scenario_features.dtype),
                    ),
                    dim=1,
                ).detach().cpu().numpy()
                scenario_feature_rows = scenario_log_payload[:, :7]
                scenario_match_rows = scenario_log_payload[:, 7:].astype(np.bool_, copy=False)
                valid = scenario_match_rows[:, selected_scenario_index]
                scenario_match_counts = scenario_match_rows.sum(axis=0)
                for scenario_index, scenario in enumerate(SCENARIOS):
                    scenario_id = scenario.scenario_id
                    total_matches[scenario_id] += int(scenario_match_counts[scenario_index])
                    action_type_counts = np.bincount(
                        action_array[scenario_match_rows[:, scenario_index], 0],
                        minlength=ACTION_DIMS[0],
                    )
                    for action_type_index in np.flatnonzero(action_type_counts):
                        action_name = ActionType(int(action_type_index)).name
                        action_counts[scenario_id][action_name] = (
                            action_counts[scenario_id].get(action_name, 0)
                            + int(action_type_counts[action_type_index])
                        )

                identities = semantic_state["identities"]
                for player_row in range(PLAYERS_PER_LOBBY):
                    identity = identities[player_row]
                    if not isinstance(identity, dict):
                        raise RuntimeError("Native scenario identity row is invalid.")
                    player_id = int(identity["player_id"])
                    matched_ids = [
                        SCENARIOS[int(index)].scenario_id
                        for index in np.flatnonzero(scenario_match_rows[player_row])
                    ]
                    _write_jsonl(decision_path, {
                        "step": global_step, "update": update, "lobby_seed": args.seed,
                        "player_id": player_id,
                        "semantic_global_features": scenario_feature_rows[player_row].tolist(),
                        "scenario_ids": matched_ids,
                        "original_action": reference_array[player_row].tolist(),
                        "finetuned_action": candidate_greedy_array[player_row].tolist(),
                        "training_action": int(action_array[player_row, 0]),
                        "original_type_probabilities": reference_type_probs[player_row].round(7).tolist(),
                        "finetuned_type_probabilities": candidate_type_probs[player_row].round(7).tolist(),
                    })

                _, rewards_raw, player_dones_raw, _ = env.step(
                    action_batch, return_observations=False, return_infos=False,
                )
                lobby_done = bool(env.get_lobby_done_batch()[0])
                rewards = np.asarray(rewards_raw, dtype=np.float32).reshape(-1)
                dones = np.asarray(player_dones_raw, dtype=np.float32).reshape(-1)
                episode_reward += rewards
                matched_count = int(np.count_nonzero(valid))
                matched_transitions += matched_count
                selected_scenario_transitions_total += matched_count

                next_payload = env.native_ppo_input(catalog_map, semantic_contract["sha256"])
                if next_payload is None:
                    raise RuntimeError("Native auto-reset PPO input carrier is required after every step.")
                next_input = NativePPOInputBatch.from_native_payload(next_payload, device)
                native_transition_metadata = build_native_rollout_transition_metadata(
                    ppo_input, next_input
                )
                rollout.add(
                    obs_tensor,
                    torch.as_tensor(action_array, dtype=torch.long, device=device),
                    logprobs,
                    torch.as_tensor(rewards, dtype=torch.float32, device=device),
                    torch.as_tensor(dones, dtype=torch.float32, device=device),
                    values,
                    masks,
                    trajectory_valid=torch.ones(PLAYERS_PER_LOBBY, dtype=torch.bool, device=device),
                    optimization_valid=torch.as_tensor(valid, dtype=torch.bool, device=device),
                    semantic_state=semantic_state,
                    native_metadata=native_transition_metadata,
                )
                last_done = dones
                global_step += 1
                current_input = next_input

                if lobby_done:
                    terminal_info = env.get_terminal_lobby_snapshot(0)
                    _write_jsonl(scenario_path, {
                        "update": update, "step": global_step, "seed": args.seed,
                        "episode_rewards": episode_reward.tolist(),
                        "scenario_matches": total_matches,
                        "terminal_state": terminal_info["players"],
                    })
                    # LobbyVectorEnv already auto-resets terminal lobbies.
                    episode_reward.fill(0.0)

            with torch.no_grad():
                next_value = policy.get_value(native_input=current_input)
            rollout.compute_returns_and_advantages(
                next_value, torch.as_tensor(last_done, dtype=torch.float32, device=device),
                gamma=0.99, gae_lambda=0.95,
            )

            if matched_transitions >= args.min_scenario_transitions:
                metrics = ppo.update(rollout, batch_size=args.batch_size, epochs=args.ppo_epochs) or {}
            else:
                metrics = {"optimizer_steps": 0, "early_stop": False, "approx_kl_max": 0.0}
                if matched_transitions:
                    print(
                        f"update={update}: apenas {matched_transitions} transições elegíveis; "
                        f"mínimo={args.min_scenario_transitions}, update ignorado"
                    )
            optimizer_steps_total += int(metrics.get("optimizer_steps", 0))
            head_drift, head_drift_limit = _project_trainable_heads_to_reference(
                policy, original_policy, args.max_type_head_drift
            )
            metrics_row = {
                "update": update, "matched_transitions": matched_transitions,
                "mean_reward": float(rollout.rewards[:rollout.ptr].mean().item()),
                "trainable_heads_relative_drift_before_projection": head_drift,
                "trainable_heads_relative_drift_limit": head_drift_limit,
                **{key: value for key, value in metrics.items()
                   if isinstance(value, (int, float, bool))},
            }
            _write_jsonl(update_path, metrics_row)
            writer.add_scalar("fine_tuning/matched_transitions", matched_transitions, update)
            writer.add_scalar("fine_tuning/mean_reward", metrics_row["mean_reward"], update)
            print(
                f"update={update}/{args.updates} matched={matched_transitions} "
                f"optimizer_steps={metrics_row.get('optimizer_steps', 0)}"
            )

        if optimizer_steps_total <= 0 or selected_scenario_transitions_total <= 0:
            raise RuntimeError(
                f"O cenário {selected_scenario.scenario_id} não gerou transições "
                "suficientes para nenhum update PPO. Nenhum checkpoint será salvo."
            )

        # Always save a distinct fine-tuned artifact; never overwrite the source.
        finetuned_payload = {
            "policy": policy.state_dict(),
            # Do not serialize the partial optimizer: the main Trainer has a
            # different full-parameter optimizer and must initialize it fresh.
            "update": 0,
            "fine_tuning": metadata,
            "source_checkpoint_sha256": metadata["checkpoint_sha256"],
        }
        # Preserve the exact semantic lineage of the source checkpoint. Never
        # manufacture missing manifests for historical weights.
        for contract_key in (
            "action_mask_contract", "critic_mask_input_contract",
            "semantic_state_contract", "reward_contract",
        ):
            if contract_key in original_checkpoint:
                finetuned_payload[contract_key] = original_checkpoint[contract_key]
        torch.save(finetuned_payload, output)
        metadata["finetuned_checkpoint_sha256"] = _sha256(output)
        (reports_dir / "experiment_config.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (reports_dir / "scenario_catalog.json").write_text(
            json.dumps([item.to_dict() for item in SCENARIOS], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        summary = {
            "checkpoint_original": _display_path(checkpoint_path),
            "checkpoint_finetuned": _display_path(output),
            "repository_commit": repository_commit,
            "source_checkpoint_sha256": metadata["checkpoint_sha256"],
            "finetuned_checkpoint_sha256": metadata["finetuned_checkpoint_sha256"],
            "selected_scenario": selected_scenario.scenario_id,
            "selected_scenario_transitions": selected_scenario_transitions_total,
            "optimizer_steps_total": optimizer_steps_total,
            "scenario_matches": total_matches,
            "scenario_action_counts": action_counts,
            "matched_transitions_total": int(sum(total_matches.values())),
            "warning": (
                "Scenarios are matched on naturally reached native states. "
                "The current C++ API exposes no arbitrary state injection."
            ),
        }
        summary_path = reports_dir / "training_summary.json"
        summary_path.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        record_training(selected_scenario.scenario_id, output, summary_path)
        print(f"Checkpoint fine-tuned salvo em: {output}")
        print("Cenário registrado como TREINADO; o próximo permanece bloqueado até aprovação.")
        print(f"Relatórios e logs: {run_dir}")
    finally:
        if writer is not None:
            writer.close()
        env.close()


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        default=str(ROOT / "economy_finetuning" / "config.json"),
        help="Arquivo JSON com defaults do fine-tuning",
    )
    parser.add_argument(
        "--scenario", required=True,
        choices=[item.scenario_id for item in SCENARIOS if item.trainable],
        help="Treina exclusivamente este cenário; os demais ficam em monitoramento.",
    )
    parser.add_argument("--checkpoint", required=True, help="Checkpoint original .pt")
    parser.add_argument("--output", default=None, help="Checkpoint de saída; por padrão usa nome único")
    parser.add_argument("--run-dir", default=None, help="Diretório da execução; por padrão usa nome único")
    parser.add_argument("--updates", type=int, default=100)
    parser.add_argument("--rollout-steps", type=int, default=128)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--ppo-epochs", type=int, default=2)
    parser.add_argument("--learning-rate", type=float, default=1e-5)
    parser.add_argument("--clip-coef", type=float, default=0.1)
    parser.add_argument("--target-kl", type=float, default=0.01)
    parser.add_argument("--entropy-coef", type=float, default=0.002)
    parser.add_argument("--max-type-head-drift", type=float, default=0.02)
    parser.add_argument("--min-scenario-transitions", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261105)
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    known_defaults = {
        "updates", "rollout_steps", "batch_size", "ppo_epochs",
        "learning_rate", "clip_coef", "target_kl", "entropy_coef",
        "max_type_head_drift", "min_scenario_transitions", "seed",
    }
    config_parser = argparse.ArgumentParser(add_help=False)
    config_parser.add_argument(
        "--config",
        default=str(ROOT / "economy_finetuning" / "config.json"),
    )
    config_args, _ = config_parser.parse_known_args()
    config_path = Path(config_args.config).expanduser().resolve()
    if config_path.is_file():
        config_values = json.loads(config_path.read_text(encoding="utf-8"))
        parser.set_defaults(**{
            key: value for key, value in config_values.items()
            if key in known_defaults
        })
    args = parser.parse_args()
    if args.updates <= 0 or args.rollout_steps <= 0 or args.batch_size <= 0 or args.ppo_epochs <= 0:
        parser.error("updates, rollout-steps, batch-size e ppo-epochs devem ser positivos")
    if not 0 < args.clip_coef < 1 or args.learning_rate <= 0 or args.target_kl <= 0:
        parser.error("clip-coef, learning-rate ou target-kl inválido")
    if args.max_type_head_drift <= 0 or args.min_scenario_transitions <= 0:
        parser.error("max-type-head-drift e min-scenario-transitions devem ser > 0")
    return args


if __name__ == "__main__":
    run(parse_args())
