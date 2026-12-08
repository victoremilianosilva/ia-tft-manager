
import torch
import torch.optim as optim
import numpy as np
import os
import json
import random
from collections import deque
from pathlib import Path

from rich.console import Console
from rich.progress import (
    BarColumn,
    Progress,
    TaskProgressColumn,
    TextColumn,
    TimeElapsedColumn,
    TimeRemainingColumn,
)

from training_config import TrainingConfig, cosine_lr_factor

from cpp_lobby_env import (
    CppTFTLobbyWrapper,
    _NativeLobbyBatchManager,
    _NativeSemanticCatalog,
)
from native_ppo_input import (
    NativePPOInputBatch,
    build_native_rollout_transition_metadata,
)

from torch.utils.tensorboard import SummaryWriter


from vector_lobby_env import LobbyVectorEnv

from policy import (
    TFTPolicy,
    migrate_policy_state_dict,
    migrate_optimizer_state_dict,
)
from action_contract import (
    ACTION_DIMS,
    MASK_SHAPES,
    ACTION_CONTRACT_ID, ACTION_CONTRACT_VERSION, ACTION_CONTRACT_HASH,
    MASK_CONTRACT_ID, MASK_CONTRACT_VERSION, MASK_CONTRACT_HASH,
    build_action_mask_checkpoint_contract,
    validate_action_mask_checkpoint_contract,
    build_critic_mask_input_checkpoint_contract,
    validate_critic_mask_input_checkpoint_contract,
)
from rollout import RolloutBuffer
from checkpoint_contract import (
    build_checkpoint_lineage_contract,
    validate_checkpoint_lineage_contract,
    build_native_ppo_input_contract,
    validate_native_ppo_input_contract,
    build_training_resume_contract,
    validate_training_resume_contract,
    capture_training_rng_state,
    restore_training_rng_state,
    optimizer_learning_rates_for_restore,
)
from reward_contract import (
    build_reward_checkpoint_contract,
    validate_reward_checkpoint_contract,
    validate_reward_batch_components,
    validate_native_action_event_contexts,
    RewardOutcomeLedger,
)
from temporal_reward import TemporalAttributionLedger
from action_efficiency import ActionEfficiencyAuditor
from unit_intent_comparison import compare_ppo_action_intents
from ppo import PPOTrainer, exponential_schedule_value
from semantic_observation import (
    SEMANTIC_GLOBAL_FEATURES,
    SEMANTIC_ITEM_OFFSET,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_NUMERIC_DIM,
    build_semantic_state_checkpoint_contract,
    catalog_identity,
    validate_semantic_state_checkpoint_contract,
)

from engine_contracts import ActionType, PLAYERS_PER_LOBBY
from training_run_manifest import (
    build_training_run_manifest,
    migrate_training_run_manifest,
    write_training_run_manifest,
)

def refresh_opgg_meta_catalog() -> None:
    """Refresh at the training entrypoint, never when Trainer is imported or constructed in tests."""
    from pathlib import Path
    project_root = Path(__file__).resolve().parent
    os.environ.setdefault("TFT_OPGG_META_CATALOG", str(project_root / "data" / "opgg_tft_meta.json"))
    if os.environ.get("TFT_OPGG_DISABLE_REFRESH", "").strip().lower() in {"1", "true", "yes"}:
        print("OP.GG refresh desabilitado por TFT_OPGG_DISABLE_REFRESH.")
        return
    import subprocess
    import sys
    collector = project_root / "scripts" / "update_opgg_meta_catalog.py"
    if not collector.is_file():
        print("⚠️ Coletor OP.GG não encontrado; usando o planejador nativo.")
        return
    try:
        command = [sys.executable, str(collector), "--if-stale"]
        configured_catalog = os.environ.get("TFT_OPGG_META_CATALOG")
        if configured_catalog:
            command.extend(["--output", configured_catalog])
        result = subprocess.run(
            command, cwd=str(project_root), capture_output=True, text=True, timeout=90,
        )
        if result.stdout.strip():
            print(result.stdout.strip())
        if result.stderr.strip():
            print(result.stderr.strip())
        if result.returncode != 0:
            print("⚠️ Catálogo OP.GG indisponível; a engine continuará com o planejador nativo.")
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"⚠️ Não foi possível atualizar OP.GG antes do treino: {exc}")


class Trainer:
    # ================================================================
    # 🏟️ CONFIGURAÇÃO DA LOBBY
    # ================================================================

    PLAYERS_PER_LOBBY = PLAYERS_PER_LOBBY

    # ================================================================
    # 🎮 ACTION SPACE
    # ================================================================

    ACTION_DIMS = ACTION_DIMS

    ACTION_DIM = len(ACTION_DIMS)

    # ================================================================
    # 🎭 MASK SHAPES
    # ================================================================

    MASK_SHAPES = MASK_SHAPES

    def __init__(
        self,
        num_envs=None,
        item_catalog_path=None,
        config=None,
    ):
        self.config = TrainingConfig.from_env(config)
        self.config.validate()
        random.seed(self.config.seed)
        np.random.seed(self.config.seed)
        torch.manual_seed(self.config.seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(self.config.seed)
        print("⚙️ Configuração efetiva do treinamento:")
        print(json.dumps(self.config.to_dict(), indent=2, ensure_ascii=False))


        # ============================================================
        # 🖥️ DEVICE
        # ============================================================

        print(
            f"GPU disponível: "
            f"{torch.cuda.is_available()}"
        )

        if torch.cuda.is_available():

            print(
                f"GPU nome: "
                f"{torch.cuda.get_device_name(0)}"
            )

            print(
                f"Memória total: "
                f"{torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB"
            )

        # Device is explicit: "auto" selects CUDA when available, while an
        # explicit "cuda" request fails loudly instead of silently falling back.
        requested_device = self.config.device
        if requested_device == "auto":
            requested_device = "cuda" if torch.cuda.is_available() else "cpu"
        if requested_device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError(
                "TFT_PPO_DEVICE=cuda was requested, but CUDA is unavailable."
            )
        self.device = torch.device(requested_device)

        # ============================================================
        # 🏟️ ENV CONFIG
        # ============================================================

        # IMPORTANTE:
        #
        # Agora num_envs representa:
        #
        #     número de LOBBIES
        #
        # e não número de jogadores.
        #
        # Exemplo:
        #
        #     num_envs = 4
        #
        #     4 lobbies
        #     × 8 jogadores
        #     = 32 agentes
        #
        self.num_envs = self.config.num_lobbies if num_envs is None else int(num_envs)
        if self.num_envs <= 0:
            raise ValueError("num_envs/num_lobbies deve ser > 0.")
        self.config.num_lobbies = self.num_envs

        self.num_agents = (
            self.num_envs
            * self.PLAYERS_PER_LOBBY
        )
        self.reward_outcome_ledger = RewardOutcomeLedger(self.num_envs)
        self.temporal_attribution_ledger = TemporalAttributionLedger()
        self.action_efficiency_auditor = ActionEfficiencyAuditor()

        print(
            f"🏟️ Lobbies: {self.num_envs}"
        )

        print(
            f"👥 Jogadores por lobby: "
            f"{self.PLAYERS_PER_LOBBY}"
        )

        print(
            f"🤖 Agentes totais: "
            f"{self.num_agents}"
        )

        # ============================================================
        # 📊 TENSORBOARD
        # ============================================================

        Path(self.config.log_dir).mkdir(parents=True, exist_ok=True)
        Path(self.config.checkpoint_path).expanduser().resolve().parent.mkdir(
            parents=True, exist_ok=True
        )
        Path(self.config.run_manifest_path).expanduser().resolve().parent.mkdir(
            parents=True, exist_ok=True
        )
        self.writer = SummaryWriter(self.config.log_dir)

        # ============================================================
        # 🏭 ENV FACTORY / ENGINE BACKEND
        # ============================================================

        print("🧩 Engine selecionada: C++ (única engine)")

        # PPO consumes the native strategic-owner projection directly.
        # Diagnostic JSONL sidecars are not enabled as a side effect of training.
        resolved_item_catalog = item_catalog_path or os.environ.get("TFT_ITEM_CATALOG_PATH")
        self._lobby_batch_manager = _NativeLobbyBatchManager(
            self.num_envs,
            self.config.seed,
            "",
            str(
                Path(resolved_item_catalog).expanduser().resolve()
                if resolved_item_catalog
                else Path(__file__).resolve().parent / "data" / "itens.json"
            ),
            self.config.lobby_workers,
        )
        print(f"🧵 Workers nativos de lobby: {self._lobby_batch_manager.worker_count}")
        env_fns = [
            (
                lambda lobby_index=lobby_index:
                CppTFTLobbyWrapper(
                    seed=self.config.seed + lobby_index,
                    item_catalog_path=resolved_item_catalog,
                    native_engine=self._lobby_batch_manager.engine(lobby_index),
                )
            )
            for lobby_index in range(self.num_envs)
        ]

        # Reset/step are submitted as one native batch. Python retains
        # semantic projection, reward audit, and PPO ownership.
        self.vec_env = LobbyVectorEnv(
            env_fns,
            batch_manager=self._lobby_batch_manager,
            capture_audit_snapshot=False,
        )
        self.vec_env.reset(seed=self.config.seed, return_observations=False)
        canonical_catalog = self.vec_env.envs[0].get_champion_id_map()
        if not isinstance(canonical_catalog, dict):
            raise RuntimeError("Native champion catalog map is required for semantic PPO projection.")
        # All lobby Engines are created by one NativeLobbyBatchManager with the
        # same catalog path; fetch the immutable catalog identity once.
        self.champion_id_map = dict(canonical_catalog)
        self.semantic_state_contract = build_semantic_state_checkpoint_contract(
            self.champion_id_map
        )
        catalog_identity_data = catalog_identity(self.champion_id_map)
        self.semantic_vocab_size = catalog_identity_data["vocab_size"]
        self.native_semantic_catalog = _NativeSemanticCatalog(
            self.champion_id_map,
            catalog_identity_data["sha256"],
            self.semantic_state_contract["sha256"],
        )

        initial_native_payload = self.vec_env.native_ppo_input(
            self.native_semantic_catalog
        )
        if initial_native_payload is None:
            raise RuntimeError("Native PPO input is required immediately after the aggregate reset.")
        self._pending_initial_ppo_input = NativePPOInputBatch.from_native_payload(
            initial_native_payload, self.device
        )
        self.obs_dim = int(self._pending_initial_ppo_input.observations.shape[-1])
        vector_observation_shape = (
            self.num_envs, self.PLAYERS_PER_LOBBY, self.obs_dim,
        )
        print(f"📐 Observation carrier dim: {self.obs_dim} (neutral scalar; no semantic features)")
        print(f"📐 Vec observation carrier shape: {vector_observation_shape}")
        print(f"📐 Semantic state numeric dim: {SEMANTIC_NUMERIC_DIM}")

        # ============================================================
        # 🧠 POLICY
        # ============================================================

        self.policy = TFTPolicy(
            self.obs_dim,
            self.ACTION_DIMS,
            semantic_vocab_size=self.semantic_vocab_size,
        ).to(self.device)

        # ============================================================
        # 💾 CHECKPOINT / OPTIMIZER / SCHEDULER
        # ============================================================

        self.start_update = 1
        checkpoint_path = self.config.checkpoint_path
        checkpoint = None
        if os.path.exists(checkpoint_path):
            print(f"📂 Carregando checkpoint nativo: {checkpoint_path}")
            checkpoint = torch.load(checkpoint_path, map_location=self.device, weights_only=False)
            if not isinstance(checkpoint, dict):
                raise RuntimeError("Checkpoint inválido: esperado um manifesto de execução nativo.")

            required_fields = (
                "policy",
                "optimizer",
                "scheduler",
                "scheduler_type",
                "update",
                "action_mask_contract",
                "critic_mask_input_contract",
                "semantic_state_contract",
                "reward_contract",
                "temporal_attribution_ledger",
                "training_resume_contract",
                "checkpoint_contract",
                "training_run_manifest",
                "native_ppo_input_contract",
                "rng_state",
            )
            missing_fields = [name for name in required_fields if name not in checkpoint]
            if missing_fields:
                raise RuntimeError(
                    "Checkpoint não pertence à linhagem PPO nativa; campos ausentes: "
                    + ", ".join(missing_fields)
                )

            validate_action_mask_checkpoint_contract(checkpoint["action_mask_contract"])
            validate_critic_mask_input_checkpoint_contract(checkpoint["critic_mask_input_contract"])
            validate_reward_checkpoint_contract(checkpoint["reward_contract"])
            discarded_temporal_sources = self.temporal_attribution_ledger.load_state_dict(
                checkpoint["temporal_attribution_ledger"],
                discard_pending_sources=True,
            )
            if discarded_temporal_sources:
                self.writer.add_scalar(
                    "temporal_attribution/pending_sources_discarded_on_resume",
                    discarded_temporal_sources,
                    int(checkpoint["update"]),
                )
            validate_semantic_state_checkpoint_contract(
                checkpoint["semantic_state_contract"], self.champion_id_map
            )
            native_ppo_input_contract = checkpoint["native_ppo_input_contract"]
            validate_native_ppo_input_contract(native_ppo_input_contract)
            validate_checkpoint_lineage_contract(
                checkpoint["checkpoint_contract"],
                self.policy.state_dict(),
                checkpoint["action_mask_contract"],
                checkpoint["critic_mask_input_contract"],
                checkpoint["semantic_state_contract"],
                checkpoint["reward_contract"],
                native_ppo_input_contract,
            )
            if not validate_training_resume_contract(
                checkpoint["training_resume_contract"], self.config.to_dict()
            ):
                raise RuntimeError(
                    "Checkpoint pertence a outra configuração de treinamento. "
                    "Inicie uma nova execução em outro diretório."
                )
            if checkpoint["scheduler_type"] != "cosine_clamped":
                raise RuntimeError("Checkpoint usa um scheduler incompatível com a linhagem nativa.")
            if isinstance(checkpoint["update"], bool) or not isinstance(checkpoint["update"], int) or checkpoint["update"] < 0:
                raise RuntimeError("Checkpoint contém índice de update inválido.")

            migrated_policy_state = migrate_policy_state_dict(
                checkpoint["policy"], self.policy.state_dict()
            )
            self.policy.load_state_dict(migrated_policy_state, strict=True)
            print("✅ Pesos nativos carregados com contratos semânticos exatos.")
        else:
            print("⚠️ Nenhum checkpoint nativo encontrado; iniciando do zero.")

        self.optimizer = optim.Adam(
            self.policy.parameters(),
            lr=self.config.learning_rate,
            eps=self.config.adam_eps,
            betas=(self.config.adam_beta1, self.config.adam_beta2),
            weight_decay=self.config.weight_decay,
        )
        if checkpoint is not None:
            self.optimizer.load_state_dict(
                migrate_optimizer_state_dict(checkpoint["optimizer"], self.policy)
            )
            print("✅ Estado completo do Adam restaurado.")

        self.scheduler = optim.lr_scheduler.LambdaLR(
            self.optimizer,
            lr_lambda=lambda step: cosine_lr_factor(
                step,
                self.config.learning_rate,
                self.config.min_learning_rate,
                self.config.lr_schedule_updates,
            ),
        )
        if checkpoint is not None:
            saved_learning_rates = optimizer_learning_rates_for_restore(
                checkpoint["optimizer"], checkpoint["scheduler"]
            )
            self.scheduler.load_state_dict(checkpoint["scheduler"])
            # LambdaLR performs an initial step during construction and can
            # overwrite the optimizer LR. Reapply the saved LR after restore.
            for group, learning_rate in zip(self.optimizer.param_groups, saved_learning_rates):
                group["lr"] = learning_rate
            self.start_update = int(checkpoint["update"]) + 1
            print(f"Retomando execucao nativa no update {self.start_update}")

        self.ppo = PPOTrainer(
            self.policy,
            self.optimizer,
            self.writer,
            clip_coef=self.config.clip_coef,
            ent_coef=self.config.entropy_coef_initial,
            vf_coef=self.config.vf_coef,
            max_grad_norm=self.config.max_grad_norm,
            target_kl=self.config.target_kl,
        )
        self.ppo.update_step = self.start_update
        self.training_run_manifest = build_training_run_manifest(
            config=self.config,
            policy=self.policy,
            semantic_state_contract=self.semantic_state_contract,
            engine=self.vec_env.envs[0]._engine,
        )
        manifest_path = Path(self.config.run_manifest_path)
        saved_run_manifest = None
        manifest_migrated = False
        if checkpoint is not None:
            saved_run_manifest = checkpoint.get("training_run_manifest")
            try:
                self.training_run_manifest, manifest_migrated = migrate_training_run_manifest(
                    saved_run_manifest, self.training_run_manifest
                )
            except (TypeError, ValueError) as exc:
                raise RuntimeError(
                    "Checkpoint sem manifesto de execução compatível com a migração "
                    "específica de intenção por unidade."
                ) from exc
        if manifest_path.exists():
            import json as _json
            with manifest_path.open("r", encoding="utf-8") as source:
                existing_manifest = _json.load(source)
            if manifest_migrated:
                is_original_manifest = (
                    existing_manifest.get("identity_sha256") == saved_run_manifest.get("identity_sha256")
                    and existing_manifest.get("manifest_sha256") == saved_run_manifest.get("manifest_sha256")
                )
                is_already_migrated = (
                    existing_manifest.get("identity_sha256") == self.training_run_manifest.get("identity_sha256")
                    and existing_manifest.get("manifest_sha256") == self.training_run_manifest.get("manifest_sha256")
                )
                if is_original_manifest:
                    write_training_run_manifest(manifest_path, self.training_run_manifest)
                    existing_manifest = self.training_run_manifest
                elif not is_already_migrated:
                    raise RuntimeError(
                        "O manifesto em disco não corresponde ao checkpoint nem à migração validada."
                    )
            if (
                existing_manifest.get("identity_sha256") != self.training_run_manifest.get("identity_sha256")
                or (
                    saved_run_manifest is not None
                    and existing_manifest.get("manifest_sha256") != self.training_run_manifest.get("manifest_sha256")
                )
            ):
                raise RuntimeError(
                    "O diretório de execução já contém um manifesto divergente. "
                    "Use um diretório de saída novo; não sobrescreva artefatos de treino."
                )
            self.training_run_manifest = existing_manifest
        else:
            write_training_run_manifest(manifest_path, self.training_run_manifest)
        self.writer.add_text(
            "training/manifest",
            json.dumps(self.training_run_manifest, indent=2, ensure_ascii=False),
            self.start_update,
        )
        self.writer.add_text(
            "training/config",
            json.dumps(self.config.to_dict(), indent=2, ensure_ascii=False),
            self.start_update,
        )
        if checkpoint is not None:
            # Restore after setup so initialization does not shift PPO RNG streams.
            restore_training_rng_state(checkpoint["rng_state"])

    # ================================================================
    # ================================================================
    # AUDITAR AÇÃO ESCOLHIDA CONTRA AS MÁSCARAS
    # ================================================================
    def _audit_selected_action_masks(self, actions, masks):
        """Audit the canonical PPO action tensor against native mask views."""
        if not isinstance(actions, torch.Tensor) or actions.dtype != torch.long:
            raise TypeError("PPO actions must be a torch.int64 tensor.")
        action_tensor = actions
        if action_tensor.ndim != 2 or action_tensor.shape[1] != self.ACTION_DIM:
            raise ValueError(
                f"Actions for mask audit must have shape [agents, {self.ACTION_DIM}]."
            )

        agent_count = action_tensor.shape[0]
        rows = torch.arange(agent_count, device=action_tensor.device)
        action_types = action_tensor[:, 0]
        type_mask = masks["type_mask"]
        type_count = type_mask.shape[1]
        type_in_range = (action_types >= 0) & (action_types < type_count)
        safe_types = action_types.clamp(0, type_count - 1)
        type_valid = type_in_range & type_mask[rows, safe_types]

        def select_mask_1d(name, indices):
            mask = masks[name]
            limit = mask.shape[1]
            in_range = (indices >= 0) & (indices < limit)
            safe_indices = indices.clamp(0, limit - 1)
            return in_range & mask[rows, safe_indices]

        def select_mask_2d(name, first_indices, second_indices):
            mask = masks[name]
            first_limit, second_limit = mask.shape[1], mask.shape[2]
            first_valid = (
                (first_indices >= 0) & (first_indices < first_limit)
            )
            second_valid = (
                (second_indices >= 0) & (second_indices < second_limit)
            )
            safe_first = first_indices.clamp(0, first_limit - 1)
            safe_second = second_indices.clamp(0, second_limit - 1)
            return (
                first_valid
                & second_valid
                & mask[rows, safe_first, safe_second]
            )

        conditional_invalid = torch.zeros_like(type_valid)
        is_buy = action_types == int(ActionType.BUY)
        conditional_invalid |= is_buy & ~select_mask_1d(
            "shop_mask", action_tensor[:, 1]
        )

        is_sell = action_types == int(ActionType.SELL)
        conditional_invalid |= is_sell & ~select_mask_1d(
            "bench_source_mask", action_tensor[:, 2]
        )

        is_move_bench = action_types == int(ActionType.MOVE_BENCH)
        bench_source = action_tensor[:, 2]
        bench_target = action_tensor[:, 3]
        conditional_invalid |= is_move_bench & ~(
            select_mask_1d("bench_move_source_mask", bench_source)
            & select_mask_2d(
                "bench_to_board_target_masks", bench_source, bench_target
            )
        )

        is_move_board = action_types == int(ActionType.MOVE_BOARD)
        board_source = action_tensor[:, 4]
        board_target = action_tensor[:, 5]
        conditional_invalid |= is_move_board & (
            ~select_mask_1d("board_source_mask", board_source)
            | ~select_mask_2d(
                "board_move_target_masks", board_source, board_target
            )
        )

        is_equip = action_types == int(ActionType.EQUIP_FROM_INVENTORY)
        item_slot = action_tensor[:, 1]
        item_target = action_tensor[:, 2]
        conditional_invalid |= is_equip & ~(
            select_mask_1d("item_inventory_mask", item_slot)
            & select_mask_1d("item_target_mask", item_target)
        )

        is_craft = action_types == int(ActionType.CRAFT_AND_EQUIP)
        component_first = action_tensor[:, 1]
        component_second = action_tensor[:, 2]
        craft_target = action_tensor[:, 3]
        conditional_invalid |= is_craft & ~(
            select_mask_1d("item_component_first_mask", component_first)
            & select_mask_2d(
                "item_component_pair_masks", component_first, component_second
            )
            & select_mask_1d("item_target_mask", craft_target)
        )

        conditional_invalid &= type_valid
        counts = torch.stack((
            (~type_valid).sum(),
            conditional_invalid.sum(),
        )).detach().to(device="cpu").tolist()
        type_invalid, conditional_invalid_count = (int(value) for value in counts)
        selected_invalid = type_invalid + conditional_invalid_count
        return {
            "actions_checked": int(agent_count),
            "type_invalid": type_invalid,
            "conditional_invalid": conditional_invalid_count,
            "selected_invalid": selected_invalid,
        }


    # 🎮 ACTIONS → DICTS
    # ================================================================

    def _actions_to_native_batch(self, actions, action_indices):
        """Shape the already-exported policy indices as one contiguous native lobby carrier."""
        values = action_indices
        expected_shape = (self.num_agents, self.ACTION_DIM)
        if not isinstance(values, np.ndarray) or values.shape != expected_shape:
            raise ValueError(
                f"Native PPO actions must have shape {expected_shape}; "
                f"received {getattr(values, 'shape', None)}."
            )
        if values.dtype != np.int64:
            raise TypeError("Native PPO action carrier must preserve int64 policy indices.")
        if not values.flags.c_contiguous:
            values = np.ascontiguousarray(values)
        TFTPolicy._validate_canonical_action_parameters(actions)
        return values.reshape(
            self.num_envs, self.PLAYERS_PER_LOBBY, self.ACTION_DIM
        )

    # 📊 REWARDS → FLAT
    # ================================================================

    def _flatten_native_agent_vector(
        self,
        values,
        name,
        *,
        dtype,
    ):
        """Flatten a validated native [lobby, player] carrier without copying."""
        if not isinstance(values, np.ndarray):
            raise TypeError(f"{name} must remain a native NumPy carrier.")
        if values.dtype != np.dtype(dtype):
            raise TypeError(
                f"{name} must preserve native dtype {np.dtype(dtype)}; received {values.dtype}."
            )

        expected_shape = (self.num_envs, self.PLAYERS_PER_LOBBY)
        if values.shape != expected_shape:
            raise ValueError(
                f"{name} has shape {values.shape}; expected {expected_shape}."
            )
        if not values.flags.c_contiguous:
            raise ValueError(f"{name} native carrier must be C-contiguous.")

        flattened = values.reshape(self.num_agents)
        if not np.shares_memory(flattened, values):
            raise RuntimeError(f"{name} flattening unexpectedly copied the native carrier.")
        return flattened

    def _save_checkpoint(self, update):
        """Atomically publish the latest resumable native PPO checkpoint."""
        target = Path(self.config.checkpoint_path).expanduser().resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(f".{target.name}.{os.getpid()}.tmp")
        try:
            torch.save(self._build_checkpoint_payload(update), temporary)
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)

    def _build_checkpoint_payload(self, update):
        """Build one exact, versioned checkpoint payload for every save boundary."""
        policy_state = self.policy.state_dict()
        action_mask_contract = build_action_mask_checkpoint_contract()
        critic_mask_contract = build_critic_mask_input_checkpoint_contract()
        reward_contract = build_reward_checkpoint_contract()
        native_input_contract = build_native_ppo_input_contract()
        return {
            "policy": policy_state,
            "optimizer": self.optimizer.state_dict(),
            "scheduler": self.scheduler.state_dict(),
            "update": int(update),
            "training_config": self.config.to_dict(),
            "scheduler_type": "cosine_clamped",
            "action_mask_contract": action_mask_contract,
            "critic_mask_input_contract": critic_mask_contract,
            "semantic_state_contract": self.semantic_state_contract,
            "native_ppo_input_contract": native_input_contract,
            "reward_contract": reward_contract,
            "temporal_attribution_ledger": self.temporal_attribution_ledger.state_dict(),
            "training_resume_contract": build_training_resume_contract(
                self.config.to_dict()
            ),
            "training_run_manifest": self.training_run_manifest,
            "rng_state": capture_training_rng_state(),
            "checkpoint_contract": build_checkpoint_lineage_contract(
                policy_state,
                action_mask_contract,
                critic_mask_contract,
                self.semantic_state_contract,
                reward_contract,
                native_input_contract,
            ),
        }

    # ================================================================
    # 🏋️ TRAIN
    # ================================================================

    def train(
        self,
        total_updates=None,
        rollout_steps=None
    ):

        total_updates = self.config.total_updates if total_updates is None else int(total_updates)
        rollout_steps = self.config.rollout_steps if rollout_steps is None else int(rollout_steps)
        if total_updates != self.config.total_updates:
            raise ValueError("total_updates deve corresponder à configuração registrada no manifesto.")
        if rollout_steps != self.config.rollout_steps:
            raise ValueError("rollout_steps deve corresponder à configuração registrada no manifesto.")
        if rollout_steps <= 0:
            raise ValueError("rollout_steps deve ser > 0.")
        self.writer.add_text(
            "training/config",
            json.dumps(self.config.to_dict(), indent=2, ensure_ascii=False),
            self.start_update,
        )
        total_updates = int(total_updates)
        if total_updates <= 0:
            raise ValueError("total_updates deve ser > 0.")
        start = self.start_update

        end = (
            start
            + total_updates
        )

        print(
            f"🔄 Executando updates "
            f"de {start} até {end - 1} "
            f"(total de {total_updates} updates)"
        )

        print(
            f"🏟️ Lobbies simultâneas: "
            f"{self.num_envs}"
        )

        print(
            f"👥 Jogadores por lobby: "
            f"{self.PLAYERS_PER_LOBBY}"
        )

        print(
            f"🤖 Agentes simultâneos: "
            f"{self.num_agents}"
        )

        # ============================================================
        # 📦 ROLLOUT BUFFER
        # ============================================================

        rollout = RolloutBuffer(
            rollout_steps,
            self.num_agents,
            self.obs_dim,
            self.ACTION_DIM,
            self.device,
            recurrent_hidden_size=self.policy.recurrent_hidden_size,
        )

        # ============================================================
        # 🔄 RESET
        # ============================================================

        current_ppo_input = self._pending_initial_ppo_input
        self._pending_initial_ppo_input = None
        if current_ppo_input is None:
            self.vec_env.reset(return_observations=False)
            initial_native_payload = self.vec_env.native_ppo_input(
                self.native_semantic_catalog
            )
            if initial_native_payload is None:
                raise RuntimeError("Native PPO input is required immediately after the aggregate reset.")
            current_ppo_input = NativePPOInputBatch.from_native_payload(
                initial_native_payload, self.device
            )

        # ============================================================
        # DONE INDIVIDUAL
        # ============================================================

        dones = torch.zeros(
            self.num_agents,
            dtype=torch.float32,
            device=self.device
        )
        recurrent_state = torch.zeros(
            (self.num_agents, self.policy.recurrent_hidden_size),
            dtype=torch.float32, device=self.device,
        )
        memory_episode_start = torch.zeros(
            self.num_agents, dtype=torch.bool, device=self.device
        )
        memory_identity_by_agent = [None] * self.num_agents

        # ============================================================
        # 📈 EPISODE RETURNS
        # ============================================================

        episode_returns = np.zeros(
            self.num_agents,
            dtype=np.float32
        )

        # Evita registrar várias vezes o mesmo episódio individual.
        episode_active = np.ones(
            self.num_agents,
            dtype=np.bool_,
        )

        # ☠️ Controle de jogadores que ainda podem gerar experiências.
        # Começam todos ativos no início das partidas.
        active_agents = np.ones(
            self.num_agents,
            dtype=np.bool_,
        )

        episode_return_window = deque(maxlen=100)
        episode_count = 0

        print(
            f"🚀 Iniciando treinamento em "
            f"{self.device}"
        )

        print(
            f"🏟️ {self.num_envs} lobbies "
            f"× {self.PLAYERS_PER_LOBBY} jogadores "
            f"= {self.num_agents} agentes"
        )

        # ============================================================
        # 🔁 UPDATE LOOP
        # ============================================================

        # 📊 Métricas das máscaras durante este update
        mask_valid_type_sum = 0.0
        mask_valid_board_move_sum = 0.0
        mask_valid_bench_move_sum = 0.0
        mask_samples = 0

        # 📊 Último snapshot acumulado da lobby
        anti_loop_totals = {}
        match_steps = np.zeros(self.num_envs, dtype=np.int64)
        completed_matches = 0
        completed_wins = 0
        placement_sum = 0.0
        placement_samples = 0
        outcome_sample_step = 0

        progress = Progress(
            TextColumn("{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            TimeElapsedColumn(),
            TimeRemainingColumn(),
            console=Console(),
            refresh_per_second=4,
            redirect_stdout=True,
            redirect_stderr=True,
        )
        progress.start()
        progress_task = progress.add_task(
            "Preparando treinamento",
            total=total_updates,
        )

        for update in range(
            start,
            end
        ):

            anti_loop_start_totals = anti_loop_totals
            mask_audit_counts = {
                "actions_checked": 0,
                "type_invalid": 0,
                "conditional_invalid": 0,
                "selected_invalid": 0,
            }
            rollout.reset()

            # --------------------------------------------------------
            # LOGGING
            # --------------------------------------------------------

            # Include item actions in the shared policy action histogram.
            action_type_counts = np.zeros(
                len(ActionType),
                dtype=np.int32
            )

            self.policy.eval()

            # ========================================================
            # 📥 COLETA DE EXPERIÊNCIAS
            # ========================================================

            for step in range(
                rollout_steps
            ):

                # ====================================================
                # 🎭 MÁSCARAS
                # ====================================================

                # The previous transition already produced the exact next-state
                # projection. Reuse it directly; otherwise ask the native batch
                # for the projection without expanding lobby rows into Python
                # player dictionaries.
                ppo_input = current_ppo_input
                obs = ppo_input.observations
                masks = ppo_input.masks
                semantic_state = ppo_input.semantic_state
                semantic_entities = semantic_state["numeric"][
                    :, SEMANTIC_GLOBAL_FEATURES:SEMANTIC_ITEM_OFFSET
                ].reshape(-1, SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES)
                unknown_semantic_champions = (
                    (semantic_entities[:, :, 0] > 0.5)
                    & (semantic_entities[:, :, 5] < 0.5)
                ).sum()

                # 📊 Quantas opções permaneceram válidas após as máscaras?
                valid_type_mean = (
                    masks["type_mask"].sum(dim=1).float().mean()
                )

                # Conta somente pares reais origem/destino; fallbacks técnicos
                # não contam quando o tipo de movimento está desabilitado.
                board_move_enabled = (
                    masks["type_mask"][:, 4].view(-1, 1, 1)
                    & masks["board_source_mask"].unsqueeze(-1)
                    & masks["board_move_target_masks"]
                )
                bench_move_enabled = (
                    masks["type_mask"][:, 3].view(-1, 1, 1)
                    & masks["bench_move_source_mask"].unsqueeze(-1)
                    & masks["bench_to_board_target_masks"]
                )

                valid_board_move_mean = (
                    board_move_enabled.sum(dim=(1, 2)).float().mean()
                )
                valid_bench_move_mean = (
                    bench_move_enabled.sum(dim=(1, 2)).float().mean()
                )

                # Transfer the three scalar diagnostics to the host together,
                # avoiding three separate device synchronizations per step.
                mask_metric_values = torch.stack((
                    unknown_semantic_champions.to(dtype=valid_type_mean.dtype),
                    valid_type_mean,
                    valid_board_move_mean,
                    valid_bench_move_mean,
                )).detach().cpu().tolist()
                self.writer.add_scalar(
                    "semantic/unknown_occupied_champion_slots",
                    int(mask_metric_values[0]),
                    update * rollout_steps + step,
                )
                mask_valid_type_sum += mask_metric_values[1]
                mask_valid_board_move_sum += mask_metric_values[2]
                mask_valid_bench_move_sum += mask_metric_values[3]

                mask_samples += 1

                # 📸 Fotografa quem pode gerar experiência neste passo.
                # A cópia precisa acontecer ANTES da ação.
                transition_valid = active_agents.copy()

                # ====================================================
                # 🤖 POLICY
                # ====================================================

                head_entropy_diagnostics = None
                # The native semantic identity is the final guard against
                # carrying a player's memory across an Engine/episode switch.
                if len(ppo_input.identities) != self.num_agents:
                    raise RuntimeError("Native PPO identities are not aligned with recurrent agents.")
                for agent_index, identity in enumerate(ppo_input.identities):
                    identity_key = (
                        identity.get("engine_instance_id"),
                        identity.get("episode_id"),
                        identity.get("player_id"),
                    )
                    if memory_identity_by_agent[agent_index] != identity_key:
                        recurrent_state[agent_index].zero_()
                        memory_episode_start[agent_index] = True
                        memory_identity_by_agent[agent_index] = identity_key
                recurrent_state_before_action = recurrent_state.detach().clone()
                with torch.no_grad():
                    if step % 10 == 0:
                        (
                            actions, logprobs, _, values,
                            head_entropy_diagnostics, recurrent_state,
                        ) = self.policy.get_action_and_value_with_entropy_diagnostics(
                            native_input=ppo_input,
                            recurrent_state=recurrent_state,
                            episode_start=memory_episode_start,
                            return_recurrent_state=True,
                        )
                    else:
                        (
                            actions, logprobs, _, values, _, recurrent_state
                        ) = self.policy._get_action_and_value_impl(
                            ppo_input.observations, masks=ppo_input.masks,
                            semantic_state=ppo_input.semantic_state,
                            compute_entropy=False,
                            recurrent_state=recurrent_state,
                            episode_start=memory_episode_start,
                            return_recurrent_state=True,
                        )

                # Compare PPO's own action-grounded unit intents with the evaluator
                # labels. This is diagnostic-only: no evaluator label enters PPO loss.
                if step % 10 == 0:
                    intent_comparison = compare_ppo_action_intents(
                        actions, ppo_input.semantic_state
                    )
                    intent_counts = torch.stack((
                        intent_comparison["evaluator_labeled_count"].to(dtype=torch.float32),
                        intent_comparison["compared_count"].to(dtype=torch.float32),
                        intent_comparison["match_count"].to(dtype=torch.float32),
                    )).detach().cpu().tolist()
                    intent_step = update * rollout_steps + step
                    evaluator_labeled_units, compared_units, matched_units = intent_counts
                    self.writer.add_scalar(
                        "unit_intent/evaluator_labeled_units", evaluator_labeled_units, intent_step
                    )
                    self.writer.add_scalar(
                        "unit_intent/compared_units", compared_units, intent_step
                    )
                    if evaluator_labeled_units > 0:
                        self.writer.add_scalar(
                            "unit_intent/comparison_coverage",
                            compared_units / evaluator_labeled_units,
                            intent_step,
                        )
                    if intent_comparison["comparison_rows"]:
                        self.writer.add_text(
                            "unit_intent/per_unit_comparison",
                            json.dumps(intent_comparison["comparison_rows"], ensure_ascii=False),
                            intent_step,
                        )
                    ppo_intent_counts = (
                        intent_comparison["predicted_intent_counts"].detach().cpu().tolist()
                    )
                    intent_names = (
                        "keep", "seek", "upgrade", "replace", "hold",
                        "sell_candidate", "unknown",
                    )
                    for intent_name, count in zip(intent_names, ppo_intent_counts):
                        self.writer.add_scalar(
                            f"unit_intent/ppo_action_labels/{intent_name}",
                            count,
                            intent_step,
                        )
                    if compared_units > 0:
                        self.writer.add_scalar(
                            "unit_intent/action_agreement",
                            matched_units / compared_units,
                            intent_step,
                        )
                        confusion_rows = (
                            intent_comparison["confusion_matrix"].detach().cpu().tolist()
                        )
                        for evaluator_index, row in enumerate(confusion_rows):
                            for ppo_index, count in enumerate(row):
                                if count:
                                    self.writer.add_scalar(
                                        f"unit_intent/confusion/{intent_names[evaluator_index]}_to_{intent_names[ppo_index]}",
                                        count,
                                        intent_step,
                                    )

                # Sample entropy diagnostics every ten rollout steps to avoid
                # CPU synchronization/logging overhead on every action batch.
                if head_entropy_diagnostics:
                    entropy_step = update * rollout_steps + step
                    entropy_rows = [
                        (head, nats_sum, normalized_sum, sample_count)
                        for head, (nats_sum, normalized_sum, sample_count)
                        in head_entropy_diagnostics.items()
                        if sample_count
                    ]
                    if entropy_rows:
                        entropy_values = torch.stack([
                            value
                            for _, nats_sum, normalized_sum, _ in entropy_rows
                            for value in (nats_sum, normalized_sum)
                        ]).detach().cpu().tolist()
                        for index, (head, _, _, sample_count) in enumerate(entropy_rows):
                            self.writer.add_scalar(
                                f"policy_entropy/{head}_nats",
                                entropy_values[index * 2] / sample_count,
                                entropy_step,
                            )
                            self.writer.add_scalar(
                                f"policy_entropy/{head}_normalized",
                                entropy_values[index * 2 + 1] / sample_count,
                                entropy_step,
                            )

                # ====================================================
                # 📊 ACTION LOGGING
                # ====================================================

                action_np = (
                    actions.detach()
                    .cpu()
                    .numpy()
                )

                action_audit = self._audit_selected_action_masks(
                    actions, masks
                )
                for key, value in action_audit.items():
                    mask_audit_counts[key] += value

                # Vectorized equivalent of the per-agent histogram loop.
                # Ignore out-of-range action IDs exactly as the old loop did.
                action_types = action_np[:, 0].astype(np.int64, copy=False)
                valid_action_types = action_types[
                    (action_types >= 0) & (action_types < len(ActionType))
                ]
                action_type_counts += np.bincount(
                    valid_action_types,
                    minlength=len(ActionType),
                ).astype(np.int32, copy=False)

                # ====================================================
                # 🎮 CONVERTER PARA LOBBIES
                # ====================================================

                lobby_actions = self._actions_to_native_batch(actions, action_indices=action_np)

                # ====================================================
                # 🏟️ EXECUTAR LOBBIES
                # ====================================================

                (
                    _next_obs_raw,
                    rewards_raw,
                    lobby_dones_raw,
                    _
                ) = self.vec_env.step(
                    lobby_actions,
                    return_observations=False,
                    return_infos=False,
                )

                # Reward/done belong to the Engine step result; next_obs may
                # instead belong to a freshly auto-reset episode.
                # Scope interning to this transition only: a native revision
                # can be shared between StepResult and next-observation metadata,
                # but never across different transitions or episodes.
                native_next_payload = self.vec_env.native_ppo_input(
                    self.native_semantic_catalog
                )
                if native_next_payload is None:
                    raise RuntimeError(
                        "Trainer requires the native auto-reset PPO input carrier."
                    )
                # Validate the exact reward carriers consumed by PPO. The native
                # auto-reset payload and step return must alias the same immutable
                # transition storage; the wrapper-only audit path is not on this hot path.
                native_rewards = native_next_payload.get("rewards")
                if not isinstance(native_rewards, np.ndarray) or not np.shares_memory(
                    rewards_raw, native_rewards
                ):
                    raise RuntimeError(
                        "Native StepResult rewards lost their shared transition owner."
                    )
                validate_reward_batch_components(
                    native_rewards,
                    native_next_payload.get("action_rewards"),
                    native_next_payload.get("combat_rewards"),
                    native_next_payload.get("placement_rewards"),
                    expected_shape=(self.num_envs, self.PLAYERS_PER_LOBBY),
                )
                validate_native_action_event_contexts(
                    native_next_payload.get("rollout_action_contexts"),
                    expected_lobbies=self.num_envs,
                )
                self.reward_outcome_ledger.validate_and_record(
                    native_next_payload.get("rollout_action_contexts"),
                    native_next_payload.get("combat_rewards"),
                    native_next_payload.get("placement_rewards"),
                )
                next_ppo_input = NativePPOInputBatch.from_native_payload(
                    native_next_payload, self.device
                )
                # Retain only the compact native transition provenance; the
                # helper keeps Trainer and economic fine-tuning on one contract.
                native_transition_metadata = build_native_rollout_transition_metadata(
                    ppo_input, next_ppo_input
                )
                current_ppo_input = next_ppo_input

                lobby_done_flags = self.vec_env.get_lobby_done_batch()
                terminal_results = (
                    self.vec_env.get_terminal_results_batch()
                    if np.any(lobby_done_flags) else None
                )
                match_steps += 1
                if np.any(lobby_done_flags) and terminal_results is None:
                    raise RuntimeError(
                        "Terminal lobbies require normalized results from NativeDecisionBatch."
                    )
                for lobby_idx in np.flatnonzero(lobby_done_flags):
                    lobby_idx = int(lobby_idx)
                    completed_matches += 1

                    native_placements, native_ranking, native_rounds = terminal_results
                    placements_row = native_placements[lobby_idx]
                    ranking_row = native_ranking[lobby_idx]
                    final_round = int(native_rounds[lobby_idx])
                    ranked_players = (
                        (int(player_id), int(placements_row[int(player_id)]))
                        for player_id in ranking_row
                        if int(player_id) >= 0
                    )

                    for player_id, placement in ranked_players:
                        if not 0 <= player_id < self.PLAYERS_PER_LOBBY:
                            continue
                        if not 1 <= placement <= self.PLAYERS_PER_LOBBY:
                            continue
                        outcome_sample_step += 1
                        placement_samples += 1
                        placement_sum += placement
                        completed_wins += int(placement == 1)
                        self.writer.add_scalar("outcomes/final_placement", placement, outcome_sample_step)
                        self.writer.add_scalar("outcomes/win", float(placement == 1), outcome_sample_step)
                        self.writer.add_scalar("outcomes/mean_placement", placement_sum / placement_samples, outcome_sample_step)
                        self.writer.add_scalar("outcomes/win_rate", completed_wins / placement_samples, outcome_sample_step)

                    self.writer.add_scalar("outcomes/matches_completed", completed_matches, completed_matches)
                    self.writer.add_scalar("outcomes/match_duration_steps", int(match_steps[lobby_idx]), completed_matches)
                    if final_round is not None:
                        self.writer.add_scalar("outcomes/match_duration_rounds", float(final_round), completed_matches)
                    match_steps[lobby_idx] = 0

                # ====================================================
                # 👀 NEXT OBS
                # ====================================================


                # ====================================================
                # ❤️ REWARDS
                # ====================================================

                rewards_np = (
                    self._flatten_native_agent_vector(
                        rewards_raw,
                        "rewards",
                        dtype=np.float32,
                    )
                )

                rewards = torch.as_tensor(
                    rewards_np,
                    dtype=torch.float32,
                    device=self.device
                )

                # ====================================================
                # ☠️ PLAYER DONES
                # ====================================================

                player_dones_np = (
                    self._flatten_native_agent_vector(
                        lobby_dones_raw,
                        "player_dones",
                        dtype=np.bool_,
                    )
                )

                # ☠️ Atualiza a atividade depois da ação.
                # A transição deste passo já foi marcada em transition_valid.

                active_by_lobby = active_agents.reshape(
                    self.num_envs, self.PLAYERS_PER_LOBBY
                )
                dones_by_lobby = player_dones_np.reshape(
                    self.num_envs, self.PLAYERS_PER_LOBBY
                )
                # Vectorized lifecycle update: terminal lobbies reactivate all
                # rows; otherwise only newly eliminated players are disabled.
                active_by_lobby[lobby_done_flags] = True
                active_by_lobby[~lobby_done_flags] &= ~dones_by_lobby[~lobby_done_flags]

                next_dones = torch.as_tensor(
                    player_dones_np,
                    dtype=torch.float32,
                    device=self.device
                )

                # ====================================================
                # 📦 ROLLOUT
                # ====================================================

                rollout.add(
                    obs,
                    actions,
                    logprobs,
                    rewards,
                    next_dones,
                    values,
                    masks,
                    trajectory_valid=transition_valid,
                    optimization_valid=transition_valid,
                    semantic_state=semantic_state,
                    native_metadata=native_transition_metadata,
                    semantic_state_finite_validated=True,
                    recurrent_state=recurrent_state_before_action,
                    episode_start=memory_episode_start,
                )
                # Preserve source event -> exact PPO transition identity and
                # classify delayed native facts before this rollout is optimized.
                temporal_results = self.temporal_attribution_ledger.observe_rollout_transition(
                    rollout,
                    step_index=rollout.ptr - 1,
                    update=update,
                    action_contexts=native_transition_metadata["action_contexts"],
                )
                # The Python auditor remains diagnostic-only. The native RewardManager
                # has already applied any eligible exact repeated-no-effect penalty;
                # these counters monitor its evidence and preserve neutral classifications.
                efficiency_counts = self.action_efficiency_auditor.observe(
                    native_transition_metadata["action_contexts"]
                )
                efficiency_step = update * rollout_steps + step
                for metric_name, metric_value in efficiency_counts.items():
                    self.writer.add_scalar(
                        f"action_efficiency_shadow/{metric_name}",
                        metric_value,
                        efficiency_step,
                    )
                for temporal_result in temporal_results:
                    self.writer.add_scalar(
                        f"temporal_attribution/{temporal_result.reason}",
                        1.0,
                        update * rollout_steps + step,
                    )
                    if temporal_result.credit_applied:
                        self.writer.add_scalar(
                            "temporal_attribution/credited_coherence_reward",
                            temporal_result.temporal_reward,
                            update * rollout_steps + step,
                        )

                # ====================================================
                # 🔄 UPDATE STATE
                # ====================================================

                dones = next_dones
                reset_memory = torch.as_tensor(
                    player_dones_np | np.repeat(lobby_done_flags, self.PLAYERS_PER_LOBBY),
                    dtype=torch.bool, device=self.device,
                )
                recurrent_state = recurrent_state.masked_fill(reset_memory.unsqueeze(-1), 0.0)
                memory_episode_start = reset_memory

                episode_returns += (
                    rewards_np
                )

                
                # ============================================================
                # 📊 EPISODE LOG — UM REGISTRO POR EPISÓDIO
                # ============================================================

                completed_agent_indices = np.flatnonzero(
                    player_dones_np & episode_active
                )
                for agent_idx in completed_agent_indices:
                    agent_idx = int(agent_idx)
                    ret = float(episode_returns[agent_idx])
                    self.writer.add_scalar(
                        "charts/episode_return",
                        ret,
                        episode_count,
                    )
                    episode_count += 1
                    episode_return_window.append(ret)
                if completed_agent_indices.size:
                    episode_returns[completed_agent_indices] = 0.0
                    episode_active[completed_agent_indices] = False

                # Terminal lobby rows reactivate together; no per-lobby
                # Python metadata loop is needed for episode bookkeeping.
                episode_active_by_lobby = episode_active.reshape(
                    self.num_envs, self.PLAYERS_PER_LOBBY
                )
                episode_returns_by_lobby = episode_returns.reshape(
                    self.num_envs, self.PLAYERS_PER_LOBBY
                )
                episode_active_by_lobby[lobby_done_flags] = True
                episode_returns_by_lobby[lobby_done_flags] = 0.0

            # Anti-loop counters are cumulative and only their update-level
            # deltas are consumed below. Read the native aggregate once here,
            # not once for every transition in the rollout.
            anti_loop_totals = self.vec_env.get_anti_loop_metrics()

            # ========================================================
            # 🧮 BOOTSTRAP VALUE
            # ========================================================

            with torch.no_grad():
                if len(next_ppo_input.identities) != self.num_agents:
                    raise RuntimeError("Next native PPO identities are not aligned with recurrent agents.")
                for agent_index, identity in enumerate(next_ppo_input.identities):
                    identity_key = (
                        identity.get("engine_instance_id"),
                        identity.get("episode_id"),
                        identity.get("player_id"),
                    )
                    if memory_identity_by_agent[agent_index] != identity_key:
                        recurrent_state[agent_index].zero_()
                        memory_episode_start[agent_index] = True
                        memory_identity_by_agent[agent_index] = identity_key

                next_value = self.policy.get_value(
                    native_input=next_ppo_input,
                    recurrent_state=recurrent_state,
                )

            # Finalize delayed transfers before GAE. If no exclusive native
            # consequence arrived in this rollout, restore the exact original
            # coherence value to its source row and preserve the existing objective.
            temporal_finalize = self.temporal_attribution_ledger.finalize_rollout(
                rollout, update
            )
            self.writer.add_scalar(
                "temporal_attribution/fallback_restored_count",
                temporal_finalize["fallback_restored_count"],
                update,
            )
            self.writer.add_scalar(
                "temporal_attribution/fallback_restored_total",
                temporal_finalize["fallback_restored_total"],
                update,
            )

            rollout.compute_returns_and_advantages(
                next_value,
                dones,
                gamma=self.config.gamma,
                gae_lambda=self.config.gae_lambda,
                next_state_valid=torch.ones(
                    self.num_agents, dtype=torch.bool, device=self.device
                ),
            )

            # ========================================================
            # 🔥 ENTROPY COEFFICIENT — PROGRESSO GLOBAL
            # ========================================================

            entropy_progress = min(
                1.0,
                max(0.0, (update - 1) / max(1, self.config.entropy_schedule_updates - 1)),
            )
            self.ppo.ent_coef = exponential_schedule_value(
                entropy_progress,
                self.config.entropy_coef_initial,
                self.config.entropy_coef_final,
                self.config.entropy_decay_rate,
            )
            self.writer.add_scalar("charts/entropy_coef", self.ppo.ent_coef, update)
            self.writer.add_scalar("training/entropy_schedule_progress", entropy_progress, update)

            # ========================================================
            # 🧠 PPO UPDATE
            # ========================================================

            self.policy.train()

            ppo_metrics = self.ppo.update(
                rollout,
                batch_size=self.config.batch_size,
                epochs=self.config.ppo_epochs,
            ) or {}
            temporal_counts = self.temporal_attribution_ledger.mark_rollout_optimized(update)
            for reason, count in temporal_counts.items():
                self.writer.add_scalar(f"temporal_attribution/count/{reason}", count, update)
            self.writer.add_scalar("training/optimizer_steps", ppo_metrics.get("optimizer_steps", 0), update)
            self.writer.add_scalar("training/grad_norm_mean", ppo_metrics.get("grad_norm_mean", 0.0), update)
            self.writer.add_scalar("training/grad_norm_max", ppo_metrics.get("grad_norm_max", 0.0), update)
            self.writer.add_scalar("training/attempted_minibatches", ppo_metrics.get("attempted_batches", 0), update)
            self.writer.add_scalar("training/processed_minibatches", ppo_metrics.get("batches_processed", 0), update)
            self.writer.add_scalar("training/early_stop", float(ppo_metrics.get("early_stop", False)), update)
            self.writer.add_scalar("training/early_stop_kl", ppo_metrics.get("early_stop_kl", 0.0), update)
            self.writer.add_scalar("training/approx_kl_max", ppo_metrics.get("approx_kl_max", 0.0), update)

            # ========================================================
            # 📉 SCHEDULER
            # ========================================================

            lr_used_for_update = float(self.optimizer.param_groups[0]["lr"])
            self.writer.add_scalar(
                "charts/learning_rate_before_scheduler",
                lr_used_for_update,
                update,
            )
            if int(ppo_metrics.get("optimizer_steps", 0)) > 0:
                self.scheduler.step()
                self.writer.add_scalar("training/scheduler_stepped", 1.0, update)
            else:
                self.writer.add_scalar("training/scheduler_stepped", 0.0, update)

            current_lrs = [float(group["lr"]) for group in self.optimizer.param_groups]
            current_lr = current_lrs[0]

            self.writer.add_scalar(
                "charts/learning_rate",
                current_lr,
                update
            )
            self.writer.add_scalar("charts/learning_rate_min", min(current_lrs), update)
            self.writer.add_scalar("charts/learning_rate_max", max(current_lrs), update)
            if self.ppo.target_kl is not None:
                self.writer.add_scalar("ppo/target_kl", float(self.ppo.target_kl), update)
  
            # ========================================================
            # 📊 GENERAL LOGS
            # ========================================================
            mean_reward = None
            valid_mask = rollout.optimization_valid[:rollout.ptr]

            if valid_mask.any():

                valid_rewards = (
                    rollout.rewards[:rollout.ptr][valid_mask]
                )

                valid_values = (
                    rollout.values[:rollout.ptr][valid_mask]
                )

                valid_advantages = (
                    rollout.advantages[:rollout.ptr][valid_mask]
                )

                mean_reward = valid_rewards.mean().item()

                self.writer.add_scalar(
                    "charts/mean_reward",
                    mean_reward,
                    update
                )

                self.writer.add_scalar(
                    "charts/value_mean",
                    valid_values.mean().item(),
                    update
                )

                self.writer.add_scalar(
                    "charts/advantage_mean",
                    valid_advantages.mean().item(),
                    update
                )

                # ========================================================
                # 🔄 ANTI-LOOP — TENSORBOARD
                # ========================================================

                # Contadores cumulativos e deltas por update.
                anti_loop_delta = {}
                counter_reset_detected = False
                for key, value in anti_loop_totals.items():
                    previous_value = anti_loop_start_totals.get(key, 0)
                    if value < previous_value:
                        counter_reset_detected = True
                        delta_value = value
                    else:
                        delta_value = value - previous_value
                    anti_loop_delta[key] = delta_value
                    self.writer.add_scalar(f"anti_loop/{key}", value, update)
                    self.writer.add_scalar(f"anti_loop_delta/{key}", delta_value, update)

                self.writer.add_scalar("anti_loop/counter_reset_detected", float(counter_reset_detected), update)
                delta_attempts = anti_loop_delta.get("execution_attempts", 0)
                delta_blocks = anti_loop_delta.get("execution_blocks", 0)
                self.writer.add_scalar(
                    "anti_loop/execution_block_rate_update",
                    delta_blocks / delta_attempts if delta_attempts > 0 else 0.0,
                    update,
                )

                # 📉 Proporção cumulativa de tentativas bloqueadas
                attempts = anti_loop_totals.get(
                    "execution_attempts", 0
                )

                blocks = anti_loop_totals.get(
                    "execution_blocks", 0
                )

                block_rate = (
                    blocks / attempts
                    if attempts > 0
                    else 0.0
                )

                self.writer.add_scalar(
                    "anti_loop/execution_block_rate",
                    block_rate,
                    update,
                )

                # Bloqueios durante a criação da máscara são distintos dos
                # bloqueios na execução de uma ação amostrada.
                board_candidates = anti_loop_delta.get("mask_board_move_candidates", 0)
                board_blocked = (
                    anti_loop_delta.get("mask_board_move_blocked_anti_loop", 0)
                    + anti_loop_delta.get("mask_board_move_blocked_seen_state", 0)
                )
                bench_candidates = anti_loop_delta.get("mask_bench_move_candidates", 0)
                bench_blocked = (
                    anti_loop_delta.get("mask_bench_move_blocked_anti_loop", 0)
                    + anti_loop_delta.get("mask_bench_move_blocked_seen_state", 0)
                )
                self.writer.add_scalar(
                    "mask_audit/board_move_candidate_filter_rate",
                    board_blocked / board_candidates if board_candidates > 0 else 0.0,
                    update,
                )
                self.writer.add_scalar(
                    "mask_audit/bench_to_board_candidate_filter_rate",
                    bench_blocked / bench_candidates if bench_candidates > 0 else 0.0,
                    update,
                )
                self.writer.add_scalar(
                    "mask_audit/board_move_candidates_update",
                    board_candidates,
                    update,
                )
                self.writer.add_scalar(
                    "mask_audit/bench_to_board_candidates_update",
                    bench_candidates,
                    update,
                )

                # Auditoria das ações amostradas contra as máscaras.
                checked = max(1, mask_audit_counts["actions_checked"])
                for key in ("actions_checked", "type_invalid", "conditional_invalid", "selected_invalid"):
                    self.writer.add_scalar(f"mask_audit/{key}", mask_audit_counts[key], update)
                self.writer.add_scalar(
                    "mask_audit/selected_invalid_rate",
                    mask_audit_counts["selected_invalid"] / checked,
                    update,
                )

                # 🎭 Médias das máscaras neste update
                if mask_samples > 0:
                    self.writer.add_scalar(
                        "anti_loop/valid_action_types_mean",
                        mask_valid_type_sum / mask_samples,
                        update,
                    )

                    self.writer.add_scalar(
                        "mask_audit/valid_board_move_pairs_mean",
                        mask_valid_board_move_sum / mask_samples,
                        update,
                    )

                    self.writer.add_scalar(
                        "mask_audit/valid_bench_to_board_pairs_mean",
                        mask_valid_bench_move_sum / mask_samples,
                        update,
                    )

            # ========================================================
            # 👥 AGENTS
            # ========================================================

            self.writer.add_scalar(
                "selfplay/num_lobbies",
                self.num_envs,
                update
            )

            self.writer.add_scalar(
                "selfplay/players_per_lobby",
                self.PLAYERS_PER_LOBBY,
                update
            )

            self.writer.add_scalar(
                "selfplay/total_agents",
                self.num_agents,
                update
            )

            self.writer.add_scalar(
                "semantic/catalog_vocab_size",
                self.semantic_vocab_size,
                update,
            )

            # ========================================================
            # 📈 EPISODE RETURN
            # ========================================================

            if episode_return_window:

                self.writer.add_scalar(
                    "charts/episode_return_mean_100",
                    sum(episode_return_window) / len(episode_return_window),
                    update
                )

            # ========================================================
            # 🏆 PRINT
            # ========================================================

            if update % 5 == 0 and mean_reward is not None:

                print(
                    f"📊 UPDATE {update} | "
                    f"Reward: "
                    f"{mean_reward:.3f} | "
                    f"Agents: {self.num_agents} | "
                    f"Ent: "
                    f"{self.ppo.ent_coef:.5f}"
                )

                # ----------------------------------------------------
                # ACTION COUNTS
                # ----------------------------------------------------

                for idx, count in enumerate(
                    action_type_counts
                ):

                    try:

                        action_name = (
                            ActionType(
                                idx
                            ).name
                        )

                    except ValueError:

                        action_name = (
                            f"UNKNOWN_{idx}"
                        )

                    self.writer.add_scalar(
                        f"actions/{action_name}",
                        count,
                        update
                    )

            # ========================================================
            # 💾 CHECKPOINT
            # ========================================================

            if update % 40 == 0:

                self._save_checkpoint(update)

                print(
                    f"💾 Checkpoint salvo | "
                    f"update={update}"
                )

            # Atualiza a barra uma vez por update, usando métricas já calculadas.
            reward_label = f"{mean_reward:.3f}" if mean_reward is not None else "n/a"
            kl_value = ppo_metrics.get("approx_kl_max")
            kl_label = f"{float(kl_value):.4f}" if kl_value is not None else "n/a"
            progress.update(
                progress_task,
                completed=update - start + 1,
                description=(
                    f"Treino | reward {reward_label} | "
                    f"LR {current_lr:.2e} | Ent {self.ppo.ent_coef:.4f} | "
                    f"KL {kl_label}"
                ),
            )

        progress.stop()

        # Salva o último update mesmo quando não for múltiplo de 40.
        self._save_checkpoint(end - 1)
        print(f"💾 Checkpoint final salvo | update={end - 1}")

        # ============================================================
        # 🔚 CLOSE
        # ============================================================

        self.vec_env.close()

        self.writer.close()


# ====================================================================
# 🚀 MAIN
# ====================================================================

if __name__ == "__main__":
    raise SystemExit(
        "O módulo trainer.py é uma biblioteca. Use "
        "'python train_native.py --output-dir <diretorio> --seed <seed>' "
        "para iniciar uma execução nativa reproduzível."
    )
