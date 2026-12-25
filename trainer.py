
import torch
import torch.optim as optim
import numpy as np
import os
import json
import random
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
    PPO_STRATEGY_CONTRACT_ID,
    PPO_STRATEGY_CHOICES,
)
from native_ppo_input import (
    NativePPOInputBatch,
    build_native_rollout_transition_metadata,
)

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
from hierarchical_rollout_contract import (
    HIERARCHICAL_ROLLOUT_CONTRACT_ID,
    HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
    STRATEGY_CHOICES,
    STRATEGY_NATIVE_CONTRACT_ID,
    build_composition_plan_metadata,
    build_hierarchical_rollout_contract,
    validate_hierarchical_rollout_checkpoint_contract,
)
from checkpoint_contract import (
    build_checkpoint_lineage_contract,
    validate_checkpoint_lineage_contract,
    validate_checkpoint_lineage_warm_start_migration,
    validate_checkpoint_lineage_strategy_head_migration,
    validate_checkpoint_lineage_excess_gold_feature_migration,
    build_native_ppo_input_contract,
    validate_native_ppo_input_contract,
    validate_native_ppo_input_warm_start_migration,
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
)
from temporal_reward import TemporalAttributionLedger
from strategic_decision_boundary import (
    apply_strategy_decision,
    build_strategy_context,
    compute_strategy_decision_boundary,
    include_plan_revision_boundary,
)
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
    validate_semantic_state_warm_start_migration,
)

from engine_contracts import PLAYERS_PER_LOBBY
from training_run_manifest import (
    build_training_run_manifest,
    validate_training_run_manifest_compatibility,
    migrate_training_run_manifest_semantic_v8_to_v9,
    migrate_training_run_manifest_strategy_head_v1,
    migrate_training_run_manifest_excess_gold_feature,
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
        if (
            PPO_STRATEGY_CONTRACT_ID != STRATEGY_NATIVE_CONTRACT_ID
            or tuple(PPO_STRATEGY_CHOICES) != tuple(STRATEGY_CHOICES)
        ):
            raise RuntimeError(
                "Python/native PPO strategy catalogs differ; rebuild tft_engine "
                "from the same source revision before training."
            )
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
        self.temporal_attribution_ledger = TemporalAttributionLedger()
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

        # Training intentionally has no TensorBoard writer or log directory.

        Path(self.config.checkpoint_path).expanduser().resolve().parent.mkdir(
            parents=True, exist_ok=True
        )
        Path(self.config.run_manifest_path).expanduser().resolve().parent.mkdir(
            parents=True, exist_ok=True
        )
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
        # Training does not accumulate diagnostic anti-loop counters.
        self._lobby_batch_manager.set_anti_loop_metrics_enabled(False)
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
        semantic_schema_migration = False
        excess_gold_feature_migration = False
        strategic_head_migration = False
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

            strategic_head_migration = (
                "strategy_head.weight" not in checkpoint["policy"]
                and "strategy_head.bias" not in checkpoint["policy"]
            )
            if (
                ("strategy_head.weight" in checkpoint["policy"])
                != ("strategy_head.bias" in checkpoint["policy"])
            ):
                raise RuntimeError("Checkpoint contains an incomplete strategic policy head.")
            rollout_migration = validate_hierarchical_rollout_checkpoint_contract(
                checkpoint.get("hierarchical_rollout_contract"),
                checkpoint["policy"],
            )
            if rollout_migration == "legacy_action_only":
                print(
                    "✅ Checkpoint action-only migrado explicitamente para o contrato "
                    "de rollout hierárquico v1; pesos, Adam, scheduler e RNG serão preservados."
                )

            validate_action_mask_checkpoint_contract(checkpoint["action_mask_contract"])
            validate_critic_mask_input_checkpoint_contract(checkpoint["critic_mask_input_contract"])
            validate_reward_checkpoint_contract(checkpoint["reward_contract"])
            discarded_temporal_sources = self.temporal_attribution_ledger.load_state_dict(
                checkpoint["temporal_attribution_ledger"],
                discard_pending_sources=True,
            )
            if discarded_temporal_sources:
                print(
                    f"Descartando {discarded_temporal_sources} fontes temporais pendentes "
                    "no limite do checkpoint."
                )
            saved_semantic_contract = checkpoint["semantic_state_contract"]
            saved_semantic_payload = (
                saved_semantic_contract.get("contract", {})
                if isinstance(saved_semantic_contract, dict) else {}
            )
            if (
                saved_semantic_payload.get("contract_id") == "tft.ppo.semantic-native-state.v9"
                and not strategic_head_migration
            ):
                saved_encoder = checkpoint["policy"].get("semantic_encoder.0.weight")
                current_encoder = self.policy.state_dict().get("semantic_encoder.0.weight")
                excess_gold_feature_migration = (
                    isinstance(saved_encoder, torch.Tensor)
                    and isinstance(current_encoder, torch.Tensor)
                    and saved_encoder.ndim == 2
                    and current_encoder.ndim == 2
                    and saved_encoder.shape[0] == current_encoder.shape[0]
                    and saved_encoder.shape[1] + 1 == current_encoder.shape[1]
                )
            if saved_semantic_payload.get("contract_id") == "tft.ppo.semantic-native-state.v8":
                validate_semantic_state_warm_start_migration(
                    saved_semantic_contract, self.champion_id_map
                )
                semantic_schema_migration = True
            else:
                validate_semantic_state_checkpoint_contract(
                    saved_semantic_contract, self.champion_id_map
                )

            native_ppo_input_contract = checkpoint["native_ppo_input_contract"]
            if semantic_schema_migration:
                validate_native_ppo_input_warm_start_migration(native_ppo_input_contract)
                validate_checkpoint_lineage_warm_start_migration(
                    checkpoint["checkpoint_contract"],
                    checkpoint["policy"],
                    self.policy.state_dict(),
                    checkpoint["action_mask_contract"],
                    checkpoint["critic_mask_input_contract"],
                    saved_semantic_contract,
                    self.semantic_state_contract,
                    checkpoint["reward_contract"],
                    native_ppo_input_contract,
                )
            elif excess_gold_feature_migration:
                validate_native_ppo_input_contract(native_ppo_input_contract)
                validate_checkpoint_lineage_excess_gold_feature_migration(
                    checkpoint["checkpoint_contract"],
                    checkpoint["policy"],
                    self.policy.state_dict(),
                    checkpoint["action_mask_contract"],
                    checkpoint["critic_mask_input_contract"],
                    saved_semantic_contract,
                    checkpoint["reward_contract"],
                    native_ppo_input_contract,
                )
            elif strategic_head_migration:
                validate_native_ppo_input_contract(native_ppo_input_contract)
                validate_checkpoint_lineage_strategy_head_migration(
                    checkpoint["checkpoint_contract"],
                    checkpoint["policy"],
                    self.policy.state_dict(),
                    checkpoint["action_mask_contract"],
                    checkpoint["critic_mask_input_contract"],
                    saved_semantic_contract,
                    checkpoint["reward_contract"],
                    native_ppo_input_contract,
                )
            else:
                validate_native_ppo_input_contract(native_ppo_input_contract)
                validate_checkpoint_lineage_contract(
                    checkpoint["checkpoint_contract"],
                    checkpoint["policy"],
                    checkpoint["action_mask_contract"],
                    checkpoint["critic_mask_input_contract"],
                    saved_semantic_contract,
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

            migrated_policy_state = migrate_policy_state_dict(checkpoint["policy"], self.policy.state_dict())
            self.policy.load_state_dict(migrated_policy_state, strict=True)
            if semantic_schema_migration and strategic_head_migration:
                print("✅ Checkpoint v8/action-only migrado explicitamente para v9/hierarchical; pesos antigos e Adam preservados, nova cabeça inicializada.")
            elif semantic_schema_migration:
                print("✅ Checkpoint semântico v8 migrado explicitamente para v9; pesos e Adam preservados.")
            elif excess_gold_feature_migration:
                print("✅ Checkpoint semântico v9 migrado explicitamente; nova feature de excedente inicializada sem alterar os pesos anteriores.")
            elif strategic_head_migration:
                print("✅ Checkpoint action-only migrado explicitamente; pesos antigos e Adam preservados, nova cabeça inicializada.")
            else:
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
        if checkpoint is not None:
            saved_run_manifest = checkpoint.get("training_run_manifest")
            try:
                if semantic_schema_migration:
                    self.training_run_manifest = migrate_training_run_manifest_semantic_v8_to_v9(
                        saved_run_manifest, self.training_run_manifest
                    )
                elif excess_gold_feature_migration:
                    self.training_run_manifest = migrate_training_run_manifest_excess_gold_feature(
                        saved_run_manifest, self.training_run_manifest
                    )
                elif strategic_head_migration:
                    self.training_run_manifest = migrate_training_run_manifest_strategy_head_v1(
                        saved_run_manifest, self.training_run_manifest
                    )
                else:
                    validate_training_run_manifest_compatibility(
                        saved_run_manifest, self.training_run_manifest
                    )
                    # Preserve the original run provenance for an exact-contract resume.
                    self.training_run_manifest = saved_run_manifest
            except (TypeError, ValueError) as exc:
                raise RuntimeError(
                    "Checkpoint incompatível com a identidade atual do treinamento. "
                    "Não é possível reaproveitá-lo; inicie uma nova execução "
                    "em um diretório de saída separado. O checkpoint original foi preservado."
                ) from exc

        if manifest_path.exists():
            import json as _json
            with manifest_path.open("r", encoding="utf-8") as source:
                existing_manifest = _json.load(source)
            if (
                (semantic_schema_migration or strategic_head_migration)
                and saved_run_manifest is not None
                and existing_manifest.get("manifest_sha256")
                    == saved_run_manifest.get("manifest_sha256")
            ):
                # Replace only the exact parent manifest from this checkpoint
                # with the hash-bound migration record produced above.
                write_training_run_manifest(manifest_path, self.training_run_manifest)
            elif (
                existing_manifest.get("identity_sha256")
                != self.training_run_manifest.get("identity_sha256")
                or (
                    checkpoint is not None
                    and existing_manifest.get("manifest_sha256")
                    != self.training_run_manifest.get("manifest_sha256")
                )
            ):
                raise RuntimeError(
                    "O diretório de execução já contém um manifesto divergente. "
                    "Use um diretório de saída novo; não sobrescreva artefatos de treino."
                )
            else:
                self.training_run_manifest = existing_manifest
        else:
            write_training_run_manifest(manifest_path, self.training_run_manifest)
        if checkpoint is not None:
            # Restore after setup so initialization does not shift PPO RNG streams.
            restore_training_rng_state(checkpoint["rng_state"])

    def _actions_to_native_batch(self, actions, action_indices):
        """Submit sampled PPO action indices without evaluator/heuristic replacement.

        Engine-side forced or fallback behavior is execution evidence only. It is
        reported through native transition action contexts and must never rewrite
        the sampled action stored in RolloutBuffer or its PPO log-probability.
        """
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
            "hierarchical_rollout_contract": build_hierarchical_rollout_contract(),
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
        active_strategy_by_agent = torch.full(
            (self.num_agents,), -1, dtype=torch.long, device=self.device
        )
        active_composition_features_by_agent = torch.zeros(
            (self.num_agents, 16), dtype=torch.float32, device=self.device
        )
        active_composition_identity_by_agent = [None] * self.num_agents
        active_target_levels_by_agent = torch.full(
            (self.num_agents,), -1, dtype=torch.long, device=self.device
        )
        active_plan_identity_by_agent = [None] * self.num_agents
        active_plan_version_by_agent = torch.full(
            (self.num_agents,), -1, dtype=torch.long, device=self.device
        )
        active_target_level_by_agent = torch.full(
            (self.num_agents,), -1, dtype=torch.long, device=self.device
        )
        strategy_age_by_agent = torch.zeros(
            self.num_agents, dtype=torch.long, device=self.device
        )
        strategy_outcome_ema_by_agent = torch.zeros(
            self.num_agents, dtype=torch.float32, device=self.device
        )
        strategy_novelty_accumulator = torch.zeros(
            self.num_agents, dtype=torch.float32, device=self.device
        )
        strategy_reference_numeric = current_ppo_input.semantic_state["numeric"].detach().clone()
        strategy_reference_champion_ids = current_ppo_input.semantic_state["champion_ids"].detach().clone()
        strategy_reference_trait_ids = current_ppo_input.semantic_state["items"]["trait_ids"].detach().clone()

        # Active-agent mask controls valid rollout transitions.
        active_agents = np.ones(self.num_agents, dtype=np.bool_)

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
        # Reward provenance capture is opt-in; default training retains the
        # original v3 transition sidecar without reward-array copies.
        rollout_audit_path = os.environ.get("TFT_PPO_ROLLOUT_AUDIT_PATH")

        for update in range(
            start,
            end
        ):

            rollout.reset()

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

                # Snapshot which players may produce an action transition.
                transition_valid = active_agents.copy()
                transition_valid_tensor = torch.as_tensor(
                    transition_valid, dtype=torch.bool, device=self.device
                )

                # ====================================================
                # 🤖 POLICY + STRATEGIC DECISION BOUNDARY
                # ====================================================

                if len(ppo_input.identities) != self.num_agents:
                    raise RuntimeError("Native PPO identities are not aligned with recurrent agents.")
                identity_changed = torch.zeros(
                    self.num_agents, dtype=torch.bool, device=self.device
                )
                for agent_index, identity in enumerate(ppo_input.identities):
                    identity_key = (
                        identity.get("engine_instance_id"),
                        identity.get("episode_id"),
                        identity.get("player_id"),
                    )
                    if memory_identity_by_agent[agent_index] != identity_key:
                        identity_changed[agent_index] = True
                        recurrent_state[agent_index].zero_()
                        active_strategy_by_agent[agent_index] = -1
                        active_composition_features_by_agent[agent_index].zero_()
                        active_composition_identity_by_agent[agent_index] = None
                        active_target_levels_by_agent[agent_index] = -1
                        active_plan_identity_by_agent[agent_index] = None
                        active_plan_version_by_agent[agent_index] = -1
                        active_target_level_by_agent[agent_index] = -1
                        strategy_age_by_agent[agent_index] = 0
                        strategy_outcome_ema_by_agent[agent_index] = 0.0
                        strategy_novelty_accumulator[agent_index] = 0.0
                        memory_episode_start[agent_index] = True
                        memory_identity_by_agent[agent_index] = identity_key

                (
                    composition_plan_identities,
                    composition_plan_version_values,
                    target_level_values,
                ) = build_composition_plan_metadata(ppo_input.identities)
                composition_plan_versions = torch.tensor(
                    composition_plan_version_values, dtype=torch.long, device=self.device
                )
                target_levels = torch.tensor(
                    target_level_values, dtype=torch.long, device=self.device
                )
                composition_plan_identity_changed = torch.tensor(
                    [
                        active_plan_identity_by_agent[index] != composition_plan_identities[index]
                        for index in range(self.num_agents)
                    ], dtype=torch.bool, device=self.device,
                )
                current_candidate_identities = ppo_input.semantic_state.get(
                    "composition_candidate_identities", [[] for _ in range(self.num_agents)]
                )
                candidate_identity_invalidated = torch.zeros(
                    self.num_agents, dtype=torch.bool, device=self.device
                )
                current_candidate_features = ppo_input.semantic_state.get(
                    "composition_candidate_features"
                )
                transition_valid_rows = transition_valid_tensor.detach().cpu().tolist()
                for agent_index in range(self.num_agents):
                    if not transition_valid_rows[agent_index]:
                        continue
                    active_candidate_identity = active_composition_identity_by_agent[agent_index]
                    candidate_row = (
                        current_candidate_identities[agent_index]
                        if agent_index < len(current_candidate_identities) else []
                    )
                    if active_candidate_identity is None:
                        continue
                    if active_candidate_identity not in candidate_row:
                        candidate_identity_invalidated[agent_index] = True
                    elif isinstance(current_candidate_features, torch.Tensor):
                        candidate_index = candidate_row.index(active_candidate_identity)
                        active_composition_features_by_agent[agent_index].copy_(
                            current_candidate_features[agent_index, candidate_index]
                        )
                # A plan transition is reserved for a native plan identity,
                # revision, or target-level change. Losing the currently selected
                # candidate is a separate composition-intent invalidation: it
                # reopens strategic arbitration but must not masquerade as a
                # native plan revision in the rollout contract.
                plan_transition = (
                    transition_valid_tensor & ~memory_episode_start
                ) & (
                    composition_plan_identity_changed
                    | active_plan_version_by_agent.ne(composition_plan_versions)
                    | active_target_level_by_agent.ne(target_levels)
                )
                composition_intent_invalidated = (
                    plan_transition | candidate_identity_invalidated
                )
                for agent_index, row_valid in enumerate(transition_valid_rows):
                    if not row_valid:
                        continue
                    active_plan_identity_by_agent[agent_index] = composition_plan_identities[agent_index]
                    active_plan_version_by_agent[agent_index] = composition_plan_versions[agent_index]
                    active_target_level_by_agent[agent_index] = target_levels[agent_index]


                current_numeric = semantic_state["numeric"]
                current_champion_ids = semantic_state["champion_ids"]
                current_trait_ids = semantic_state["items"]["trait_ids"]
                strategy_reference_numeric = torch.where(
                    identity_changed.unsqueeze(-1), current_numeric, strategy_reference_numeric
                )
                strategy_reference_champion_ids = torch.where(
                    identity_changed.unsqueeze(-1), current_champion_ids, strategy_reference_champion_ids
                )
                strategy_reference_trait_ids = torch.where(
                    identity_changed.view(-1, 1, 1), current_trait_ids, strategy_reference_trait_ids
                )
                (
                    strategy_decision_valid,
                    strategy_novelty_accumulator,
                    strategy_novelty,
                    strategy_boundary_reason,
                ) = compute_strategy_decision_boundary(
                    transition_valid=transition_valid_tensor,
                    active_strategies=active_strategy_by_agent,
                    novelty_accumulator=strategy_novelty_accumulator,
                    current_numeric=current_numeric,
                    previous_numeric=strategy_reference_numeric,
                    current_champion_ids=current_champion_ids,
                    previous_champion_ids=strategy_reference_champion_ids,
                    current_trait_ids=current_trait_ids,
                    previous_trait_ids=strategy_reference_trait_ids,
                )
                # A native plan revision invalidates the previous composition intent.
                # Re-query the hierarchical policy at that boundary instead of
                # carrying a stale candidate embedding into actions for the new plan.
                strategy_decision_valid, strategy_boundary_reason = (
                    include_plan_revision_boundary(
                        strategy_decision_valid,
                        strategy_boundary_reason,
                        plan_transition,
                        candidate_identity_invalidated=candidate_identity_invalidated,
                    )
                )
                strategy_novelty_accumulator = torch.where(
                    composition_intent_invalidated,
                    torch.zeros_like(strategy_novelty_accumulator),
                    strategy_novelty_accumulator,
                )
                active_composition_features_by_agent[composition_intent_invalidated].zero_()
                for agent_index in torch.nonzero(
                    composition_intent_invalidated, as_tuple=False
                ).squeeze(-1).tolist():
                    active_composition_identity_by_agent[agent_index] = None
                active_target_levels_by_agent[composition_intent_invalidated] = -1
                strategy_context = build_strategy_context(
                    strategy_age_by_agent, strategy_outcome_ema_by_agent
                )
                recurrent_state_before_action = recurrent_state.detach().clone()
                previous_strategies = active_strategy_by_agent.clone()
                with torch.no_grad():
                    # Compute the recurrent state once, choose a new strategy at
                    # its evidence boundary, then condition this very action on
                    # the resulting active strategy. This avoids crediting a
                    # newly selected strategy for an action taken under the old one.
                    self.policy._validate_semantic_state_finite(
                        ppo_input.semantic_state, ppo_input.observations
                    )
                    semantic_entities = self.policy._semantic_entity_features(
                        ppo_input.semantic_state, ppo_input.observations
                    )
                    encoded_features = self.policy.encode(
                        ppo_input.observations, semantic_state=ppo_input.semantic_state,
                        semantic_entities=semantic_entities,
                    )
                    recurrent_input = recurrent_state
                    if memory_episode_start is not None:
                        recurrent_input = recurrent_input * (
                            ~memory_episode_start.to(dtype=torch.bool, device=self.device)
                        ).to(encoded_features.dtype).unsqueeze(-1)
                    strategy_recurrent_features = self.policy.recurrent_cell(
                        encoded_features, recurrent_input
                    )

                    sampled_strategies = active_strategy_by_agent.clone()
                    strategy_logprobs = torch.zeros(
                        self.num_agents, dtype=torch.float32, device=self.device
                    )
                    strategy_logits = torch.zeros(
                        (self.num_agents, len(STRATEGY_CHOICES)),
                        dtype=torch.float32, device=self.device,
                    )
                    strategy_probabilities = torch.zeros_like(strategy_logits)
                    strategy_masks = torch.zeros(
                        (self.num_agents, len(STRATEGY_CHOICES)),
                        dtype=torch.bool, device=self.device
                    )
                    if bool(strategy_decision_valid.any()):
                        selected_rows = torch.nonzero(
                            strategy_decision_valid, as_tuple=False
                        ).squeeze(-1)
                        strategy_sample = self.policy._sample_strategy_actions(
                            strategy_recurrent_features.index_select(0, selected_rows),
                            deterministic=False,
                            compute_entropy=False,
                            previous_strategies=previous_strategies.index_select(0, selected_rows),
                            strategy_context=strategy_context.index_select(0, selected_rows),
                        )
                        sampled_strategies[selected_rows] = strategy_sample["actions"]
                        strategy_logprobs[selected_rows] = strategy_sample["logprobs"]
                        strategy_logits[selected_rows] = strategy_sample["logits"]
                        strategy_probabilities[selected_rows] = strategy_sample["probabilities"]
                        strategy_masks[selected_rows] = strategy_sample["masks"]

                    composition_candidate_features = semantic_state.get(
                        "composition_candidate_features"
                    )
                    composition_candidate_mask = semantic_state.get(
                        "composition_candidate_mask"
                    )
                    if (
                        not isinstance(composition_candidate_features, torch.Tensor)
                        or tuple(composition_candidate_features.shape) != (self.num_agents, 32, 16)
                        or not isinstance(composition_candidate_mask, torch.Tensor)
                        or composition_candidate_mask.dtype != torch.bool
                        or tuple(composition_candidate_mask.shape) != (self.num_agents, 32)
                    ):
                        raise RuntimeError("Native PPO composition candidate tensors are missing or misaligned.")
                    composition_decision_valid = (
                        strategy_decision_valid & composition_candidate_mask.any(dim=-1)
                    )
                    composition_actions = torch.full(
                        (self.num_agents,), -1, dtype=torch.long, device=self.device
                    )
                    composition_logprobs = torch.zeros(
                        self.num_agents, dtype=torch.float32, device=self.device
                    )
                    composition_logits = torch.zeros(
                        (self.num_agents, 32), dtype=torch.float32, device=self.device
                    )
                    composition_probabilities = torch.zeros_like(composition_logits)
                    if bool(composition_decision_valid.any()):
                        composition_rows = torch.nonzero(
                            composition_decision_valid, as_tuple=False
                        ).squeeze(-1)
                        composition_sample = self.policy._sample_composition_actions(
                            strategy_recurrent_features.index_select(0, composition_rows),
                            composition_candidate_features.index_select(0, composition_rows),
                            composition_candidate_mask.index_select(0, composition_rows),
                            sampled_strategies.index_select(0, composition_rows),
                            deterministic=False,
                            compute_entropy=False,
                        )
                        composition_actions[composition_rows] = composition_sample["actions"]
                        composition_logprobs[composition_rows] = composition_sample["logprobs"]
                        composition_logits[composition_rows] = composition_sample["logits"]
                        composition_probabilities[composition_rows] = composition_sample["probabilities"]
                        active_composition_features_by_agent[composition_rows] = (
                            composition_candidate_features[composition_rows]
                            .gather(
                                1,
                                composition_sample["actions"].view(-1, 1, 1).expand(-1, 1, 16),
                            )
                            .squeeze(1)
                        )
                        for row_index, selected_index in zip(
                            composition_rows.tolist(),
                            composition_sample["actions"].tolist(),
                        ):
                            active_composition_identity_by_agent[row_index] = (
                                current_candidate_identities[row_index][selected_index]
                            )

                    target_level_candidate_features, target_level_candidate_mask = (
                        self.policy._target_level_candidate_features(ppo_input.semantic_state)
                    )
                    target_level_decision_valid = (
                        strategy_decision_valid & target_level_candidate_mask.any(dim=-1)
                    )
                    target_level_actions = torch.full(
                        (self.num_agents,), -1, dtype=torch.long, device=self.device
                    )
                    target_level_logprobs = torch.zeros(
                        self.num_agents, dtype=torch.float32, device=self.device
                    )
                    target_level_logits = torch.zeros(
                        (self.num_agents, 10), dtype=torch.float32, device=self.device
                    )
                    target_level_probabilities = torch.zeros_like(target_level_logits)
                    target_level_masks = torch.zeros(
                        (self.num_agents, 10), dtype=torch.bool, device=self.device
                    )
                    if bool(target_level_decision_valid.any()):
                        target_level_rows = torch.nonzero(
                            target_level_decision_valid, as_tuple=False
                        ).squeeze(-1)
                        target_level_sample = self.policy._sample_target_level_actions(
                            strategy_recurrent_features.index_select(0, target_level_rows),
                            {"numeric": ppo_input.semantic_state["numeric"].index_select(0, target_level_rows)},
                            sampled_strategies.index_select(0, target_level_rows),
                            deterministic=False,
                            compute_entropy=False,
                            active_composition_features=active_composition_features_by_agent.index_select(
                                0, target_level_rows
                            ),
                        )
                        target_level_actions[target_level_rows] = target_level_sample["actions"]
                        target_level_logprobs[target_level_rows] = target_level_sample["logprobs"]
                        target_level_logits[target_level_rows] = target_level_sample["logits"]
                        target_level_probabilities[target_level_rows] = target_level_sample["probabilities"]
                        target_level_masks[target_level_rows] = target_level_sample["masks"]
                        active_target_levels_by_agent[target_level_rows] = target_level_sample["actions"]

                    active_strategy_by_agent = apply_strategy_decision(
                        active_strategy_by_agent, sampled_strategies, strategy_decision_valid
                    )
                    (
                        actions, logprobs, _, values, _, recurrent_state
                    ) = self.policy._get_action_and_value_impl(
                        ppo_input.observations,
                        masks=ppo_input.masks,
                        semantic_state=ppo_input.semantic_state,
                        compute_entropy=False,
                        recurrent_state=recurrent_state,
                        episode_start=memory_episode_start,
                        previous_strategies=previous_strategies,
                        active_strategies=active_strategy_by_agent,
                        active_composition_features=active_composition_features_by_agent,
                        active_target_levels=active_target_levels_by_agent,
                        recurrent_features=strategy_recurrent_features,
                        semantic_state_finite_validated=True,
                        semantic_entities=semantic_entities,
                        return_recurrent_state=True,
                    )
                strategy_transition = (
                    strategy_decision_valid
                    & (previous_strategies != active_strategy_by_agent)
                )
                strategy_actions = torch.where(
                    strategy_decision_valid, sampled_strategies,
                    torch.full_like(sampled_strategies, -1),
                )
                strategy_masks &= strategy_decision_valid.unsqueeze(-1)
                strategy_age_by_agent = torch.where(
                    transition_valid_tensor,
                    torch.where(
                        strategy_transition,
                        torch.zeros_like(strategy_age_by_agent),
                        strategy_age_by_agent + 1,
                    ),
                    strategy_age_by_agent,
                )

                hierarchical_decision = {
                    "contract_id": HIERARCHICAL_ROLLOUT_CONTRACT_ID,
                    "contract_version": HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
                    "strategy_actions": strategy_actions,
                    "strategy_logprobs": strategy_logprobs,
                    "strategy_logits": strategy_logits,
                    "strategy_probabilities": strategy_probabilities,
                    "strategy_masks": strategy_masks,
                    "strategy_context": strategy_context,
                    "strategy_novelty": strategy_novelty,
                    "strategy_boundary_reason": strategy_boundary_reason,
                    "strategy_decision_valid": strategy_decision_valid,
                    "composition_actions": composition_actions,
                    "composition_logprobs": composition_logprobs,
                    "composition_logits": composition_logits,
                    "composition_probabilities": composition_probabilities,
                    "composition_decision_valid": composition_decision_valid,
                    "active_composition_features": active_composition_features_by_agent.clone(),
                    "target_level_actions": target_level_actions,
                    "target_level_logprobs": target_level_logprobs,
                    "target_level_logits": target_level_logits,
                    "target_level_probabilities": target_level_probabilities,
                    "target_level_masks": target_level_masks,
                    "target_level_decision_valid": target_level_decision_valid,
                    "active_target_levels": active_target_levels_by_agent.clone(),
                    "active_strategies": active_strategy_by_agent.clone(),
                    "previous_strategies": previous_strategies,
                    "composition_plan_identities": composition_plan_identities,
                    "composition_plan_versions": composition_plan_versions,
                    "target_levels": target_levels,
                    "plan_transition": plan_transition,
                    "strategy_transition": strategy_transition,
                }

                # ====================================================
                # 📊 ACTION LOGGING
                # ====================================================

                action_np = (
                    actions.detach()
                    .cpu()
                    .numpy()
                )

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
                if not rollout_audit_path:
                    # Preserve the existing reward-contract validation on the
                    # default path; opt-in audit mode validates the same carriers
                    # while constructing the compact v4 provenance sidecar.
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
                next_ppo_input = NativePPOInputBatch.from_native_payload(
                    native_next_payload, self.device
                )
                # Retain only the compact native transition provenance; the
                # helper keeps Trainer and economic fine-tuning on one contract.
                native_transition_metadata = build_native_rollout_transition_metadata(
                    ppo_input,
                    next_ppo_input,
                    reward_components=(
                        {
                            "total": native_rewards,
                            "action": native_next_payload.get("action_rewards"),
                            "combat": native_next_payload.get("combat_rewards"),
                            "placement": native_next_payload.get("placement_rewards"),
                        }
                        if rollout_audit_path else None
                    ),
                )
                current_ppo_input = next_ppo_input

                # Compare the next observed state against this decision's
                # baseline on the following iteration.
                strategy_reference_numeric.copy_(current_numeric)
                strategy_reference_champion_ids.copy_(current_champion_ids)
                strategy_reference_trait_ids.copy_(current_trait_ids)

                lobby_done_flags = self.vec_env.get_lobby_done_batch()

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

                # Recent factual outcomes become context for the next strategic
                # boundary. This is agent-owned history, not evaluator advice.
                strategy_outcome_ema_by_agent = torch.where(
                    transition_valid_tensor,
                    0.9 * strategy_outcome_ema_by_agent
                    + 0.1 * rewards.clamp(-1.0, 1.0),
                    strategy_outcome_ema_by_agent,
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
                    hierarchical_decision=hierarchical_decision,
                )
                # Preserve source event -> exact PPO transition identity and
                # classify delayed native facts before this rollout is optimized.
                self.temporal_attribution_ledger.observe_rollout_transition(
                    rollout,
                    step_index=rollout.ptr - 1,
                    update=update,
                    action_contexts=native_transition_metadata["action_contexts"],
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
                        active_strategy_by_agent[agent_index] = -1
                        active_composition_features_by_agent[agent_index].zero_()
                        active_composition_identity_by_agent[agent_index] = None
                        active_target_levels_by_agent[agent_index] = -1
                        active_plan_identity_by_agent[agent_index] = None
                        active_plan_version_by_agent[agent_index] = -1
                        active_target_level_by_agent[agent_index] = -1
                        strategy_age_by_agent[agent_index] = 0
                        strategy_outcome_ema_by_agent[agent_index] = 0.0
                        strategy_novelty_accumulator[agent_index] = 0.0
                        strategy_reference_numeric[agent_index].copy_(
                            next_ppo_input.semantic_state["numeric"][agent_index]
                        )
                        strategy_reference_champion_ids[agent_index].copy_(
                            next_ppo_input.semantic_state["champion_ids"][agent_index]
                        )
                        strategy_reference_trait_ids[agent_index].copy_(
                            next_ppo_input.semantic_state["items"]["trait_ids"][agent_index]
                        )
                        memory_episode_start[agent_index] = True
                        memory_identity_by_agent[agent_index] = identity_key

                next_value = self.policy.get_value(
                    native_input=next_ppo_input,
                    recurrent_state=recurrent_state,
                    active_strategies=active_strategy_by_agent,
                    active_composition_features=active_composition_features_by_agent,
                    active_target_levels=active_target_levels_by_agent,
                )

            # Finalize delayed transfers before GAE. If no exclusive native
            # consequence arrived in this rollout, restore the exact original
            # coherence value to its source row and preserve the existing objective.
            self.temporal_attribution_ledger.finalize_rollout(rollout, update)

            rollout.compute_returns_and_advantages(
                next_value,
                dones,
                gamma=self.config.gamma,
                gae_lambda=self.config.gae_lambda,
                next_state_valid=~memory_episode_start,
            )

            # Optional, cold-path audit export: one write at the completed
            # rollout/update boundary, never per action or native Engine step.
            # Unset by default; records exact transition identities and native
            # reward carriers without changing PPO inputs or optimization.
            if rollout_audit_path:
                from ppo_rollout_audit import append_rollout_audit
                append_rollout_audit(
                    rollout,
                    rollout_audit_path,
                    update=int(update),
                    training_run_manifest=self.training_run_manifest,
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
                        
            # ========================================================
            # 🧠 PPO UPDATE
            # ========================================================

            self.policy.train()

            ppo_metrics = self.ppo.update(
                rollout,
                batch_size=self.config.batch_size,
                epochs=self.config.ppo_epochs,
            ) or {}
            self.temporal_attribution_ledger.mark_rollout_optimized(update)

            # ========================================================
            # 📉 SCHEDULER
            # ========================================================

            if int(ppo_metrics.get("optimizer_steps", 0)) > 0:
                self.scheduler.step()

            current_lr = float(self.optimizer.param_groups[0]["lr"])

            # ========================================================
            # 💾 CHECKPOINT
            # ========================================================

            if update % 40 == 0:

                self._save_checkpoint(update)

                print(
                    f"💾 Checkpoint salvo | "
                    f"update={update}"
                )

            progress.update(
                progress_task,
                completed=update - start + 1,
                description=(
                    f"Treino | update {update} | "
                    f"LR {current_lr:.2e} | Ent {self.ppo.ent_coef:.4f}"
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

# ====================================================================
# 🚀 MAIN
# ====================================================================

if __name__ == "__main__":
    raise SystemExit(
        "O módulo trainer.py é uma biblioteca. Use "
        "'python train_native.py --output-dir <diretorio> --seed <seed>' "
        "para iniciar uma execução nativa reproduzível."
    )
