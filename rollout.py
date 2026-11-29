from collections.abc import Mapping, Sequence
from math import prod

import torch

from engine_contracts import PLAYERS_PER_LOBBY

from semantic_observation import (
    SEMANTIC_NUMERIC_DIM, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS,
    semantic_item_state_tensors,
)


class RolloutBuffer:
    """
    RolloutBuffer para PPO com Self-Play.

    ================================================================
    MODELO DE DADOS
    ================================================================

    O buffer NÃO precisa conhecer diretamente o conceito de "lobby".

    O Trainer pode transformar:

        N lobbies × 8 jogadores

    em:

        N * 8 agentes

    Exemplo:

        4 lobbies × 8 jogadores = 32 agentes

    O buffer então trabalha com:

        num_steps × 32

    Cada agente possui seu próprio:

        - observation
        - action
        - reward
        - done
        - value
        - advantage
        - return
        - action masks

    ================================================================
    SELF-PLAY
    ================================================================

    É importante que `dones` seja individual.

    Exemplo:

        Player 0 -> eliminado
        Player 1 -> vivo
        Player 2 -> vivo
        ...

    Então:

        dones = [1, 0, 0, 0, 0, 0, 0, 0]

    O GAE do Player 0 termina naquele ponto enquanto os outros
    continuam normalmente.

    ================================================================
    """

    def __init__(
        self,
        num_steps,
        num_envs,
        obs_dim,
        action_dim,
        device,
        mask_shapes=None,
        semantic_numeric_dim=SEMANTIC_NUMERIC_DIM,
        semantic_entity_slots=SEMANTIC_ENTITY_SLOTS,
        require_semantic_state=False,
    ):
        self.device = device

        self.num_steps = int(num_steps)

        # ============================================================
        # AGENTES
        # ============================================================
        #
        # IMPORTANTE:
        #
        # No self-play, `num_envs` representa o número de agentes
        # simultaneamente coletados pelo Trainer.
        #
        # Exemplo:
        #
        #   4 lobbies × 8 jogadores = 32
        #
        #   num_envs = 32
        #
        # ============================================================

        self.num_envs = int(num_envs)

        self.obs_dim = int(obs_dim)
        self.action_dim = int(action_dim)
        self.semantic_numeric_dim = int(semantic_numeric_dim)
        self.semantic_entity_slots = int(semantic_entity_slots)
        self.require_semantic_state = bool(require_semantic_state)
        if self.semantic_numeric_dim <= 0 or self.semantic_entity_slots <= 0:
            raise ValueError("semantic projection dimensions must be positive")

        self.total_transitions = (
            self.num_steps * self.num_envs
        )

        self.ptr = 0
        # Native transitions retain one lobby-level sidecar with pinned C++
        # owners; no per-player snapshot dictionaries or deepcopy are created.
        self._native_metadata_records = [None for _ in range(self.num_steps)]

        # ============================================================
        # DADOS PRINCIPAIS
        # ============================================================

        self.obs = torch.zeros(
            (
                self.num_steps,
                self.num_envs,
                self.obs_dim
            ),
            dtype=torch.float32,
            device=self.device
        )

        self.actions = torch.zeros(
            (
                self.num_steps,
                self.num_envs,
                self.action_dim
            ),
            dtype=torch.long,
            device=self.device
        )

        self.logprobs = torch.zeros(
            (
                self.num_steps,
                self.num_envs
            ),
            dtype=torch.float32,
            device=self.device
        )

        self.rewards = torch.zeros(
            (
                self.num_steps,
                self.num_envs
            ),
            dtype=torch.float32,
            device=self.device
        )

        # ============================================================
        # DONE INDIVIDUAL
        # ============================================================
        #
        # Cada jogador possui seu próprio episódio.
        #
        # Isso é essencial no self-play.
        #
        # Exemplo:
        #
        # P0 morreu:
        #
        # dones[t] =
        # [1, 0, 0, 0, 0, 0, 0, 0]
        #
        # O GAE do P0 é interrompido.
        # Os outros jogadores continuam.
        #
        # ============================================================

        self.dones = torch.zeros(
            (
                self.num_steps,
                self.num_envs
            ),
            dtype=torch.float32,
            device=self.device
        )

        self.values = torch.zeros(
            (
                self.num_steps,
                self.num_envs
            ),
            dtype=torch.float32,
            device=self.device
        )

        self.semantic_numeric = torch.zeros(
            (self.num_steps, self.num_envs, self.semantic_numeric_dim),
            dtype=torch.float32,
            device=self.device,
        )
        self.semantic_champion_ids = torch.zeros(
            (self.num_steps, self.num_envs, self.semantic_entity_slots),
            dtype=torch.long,
            device=self.device,
        )
        self.semantic_trait_ids = torch.zeros(
            (self.num_steps, self.num_envs, self.semantic_entity_slots, SEMANTIC_TRAIT_SLOTS),
            dtype=torch.long,
            device=self.device,
        )

        # ============================================================
        # GAE / RETURNS
        # ============================================================

        self.advantages = torch.zeros(
            (
                self.num_steps,
                self.num_envs
            ),
            dtype=torch.float32,
            device=self.device
        )

        self.returns = torch.zeros(
            (
                self.num_steps,
                self.num_envs
            ),
            dtype=torch.float32,
            device=self.device
        )

        self.trajectory_valid = torch.zeros(
            (self.num_steps, self.num_envs),
            dtype=torch.bool,
            device=self.device,
        )
        self.optimization_valid = torch.zeros_like(self.trajectory_valid)
        # Backwards-compatible alias for historical PPO batch eligibility.
        self.valid = self.optimization_valid

        # ============================================================
        # PACKED ACTION MASKS
        # ============================================================
        # Keep every action mask in one bool carrier. Named masks are views
        # over this storage and are materialized only as lightweight views
        # when the policy/minibatch interface requests them.
        self._mask_shapes = {}
        self._mask_offsets = {}
        mask_width = 0
        if mask_shapes is not None:
            for name, shape in mask_shapes.items():
                normalized_shape = tuple(int(dimension) for dimension in shape)
                if not normalized_shape or any(dimension <= 0 for dimension in normalized_shape):
                    raise ValueError(f"Invalid action mask shape for '{name}': {normalized_shape}")
                self._mask_shapes[name] = normalized_shape
                self._mask_offsets[name] = (mask_width, prod(normalized_shape))
                mask_width += prod(normalized_shape)

        self._mask_buffer = torch.zeros(
            (self.num_steps, self.num_envs, mask_width),
            dtype=torch.bool,
            device=self.device,
        )

    @property
    def masks(self):
        """Named, zero-copy views over the single packed action-mask carrier."""
        return {
            name: self._mask_buffer[
                ..., offset:offset + width
            ].view(self.num_steps, self.num_envs, *self._mask_shapes[name])
            for name, (offset, width) in self._mask_offsets.items()
        }

    def _register_masks(self, new_shapes):
        """Register late masks in one expansion, preserving collected rows."""
        normalized = {}
        for name, shape in new_shapes.items():
            normalized_shape = tuple(int(dimension) for dimension in shape)
            if not normalized_shape or any(dimension <= 0 for dimension in normalized_shape):
                raise ValueError(f"Invalid action mask shape for '{name}': {normalized_shape}")
            if name in self._mask_shapes:
                if self._mask_shapes[name] != normalized_shape:
                    raise ValueError(
                        f"Shape inválido para máscara '{name}': "
                        f"recebido={normalized_shape}, esperado={self._mask_shapes[name]}"
                    )
                continue
            normalized[name] = normalized_shape

        if not normalized:
            return

        old_width = self._mask_buffer.shape[-1]
        new_width = sum(prod(shape) for shape in normalized.values())
        expanded = torch.zeros(
            (self.num_steps, self.num_envs, old_width + new_width),
            dtype=torch.bool,
            device=self.device,
        )
        if old_width:
            expanded[..., :old_width].copy_(self._mask_buffer)
        self._mask_buffer = expanded

        offset = old_width
        for name, shape in normalized.items():
            width = prod(shape)
            self._mask_shapes[name] = shape
            self._mask_offsets[name] = (offset, width)
            offset += width

    # =================================================================
    # ADD
    # =================================================================

    def add(
        self,
        obs,
        actions,
        logprobs,
        rewards,
        dones,
        values,
        masks_dict,
        valid=None,
        semantic_state=None,
        trajectory_valid=None,
        optimization_valid=None,
        native_metadata=None,
    ):
        """
        Adiciona uma transição de todos os agentes.

        No self-play:

            obs.shape
                [num_agents, obs_dim]

            actions.shape
                [num_agents, action_dim]

            rewards.shape
                [num_agents]

            dones.shape
                [num_agents]

        Onde:

            num_agents = num_lobbies * PLAYERS_PER_LOBBY
        """
        if self.ptr >= self.num_steps:
            raise RuntimeError(
                f"RolloutBuffer cheio: "
                f"ptr={self.ptr}, "
                f"num_steps={self.num_steps}"
            )

        if valid is not None and optimization_valid is not None:
            raise ValueError("Use valid (legado) ou optimization_valid, não ambos.")
        if optimization_valid is None:
            optimization_valid = valid
        if optimization_valid is None:
            optimization_valid = torch.ones(
                self.num_envs, dtype=torch.bool, device=self.device
            )
        else:
            optimization_valid = self._to_tensor(optimization_valid, dtype=torch.bool)

        if trajectory_valid is None:
            trajectory_valid = optimization_valid
        else:
            trajectory_valid = self._to_tensor(trajectory_valid, dtype=torch.bool)

        expected_valid_shape = (self.num_envs,)
        if tuple(trajectory_valid.shape) != expected_valid_shape:
            raise ValueError("Shape inválido para trajectory_valid.")
        if tuple(optimization_valid.shape) != expected_valid_shape:
            raise ValueError("Shape inválido para optimization_valid.")
        if bool((optimization_valid & ~trajectory_valid).any()):
            raise ValueError("optimization_valid deve ser subconjunto de trajectory_valid.")

        self.trajectory_valid[self.ptr].copy_(trajectory_valid)
        self.optimization_valid[self.ptr].copy_(optimization_valid)

        # ============================================================
        # CONVERSÃO PARA TENSOR
        # ============================================================

        obs = self._to_tensor(
            obs,
            dtype=torch.float32
        )

        actions = self._to_tensor(
            actions,
            dtype=torch.long
        )

        logprobs = self._to_tensor(
            logprobs,
            dtype=torch.float32
        )

        rewards = self._to_tensor(
            rewards,
            dtype=torch.float32
        )

        dones = self._to_tensor(
            dones,
            dtype=torch.float32
        )

        values = self._to_tensor(
            values,
            dtype=torch.float32
        )

        # ============================================================
        # VALIDAR BATCH
        # ============================================================

        self._validate_step_shapes(
            obs,
            actions,
            logprobs,
            rewards,
            dones,
            values
        )
        native_metadata_present = native_metadata is not None

        if semantic_state is None:
            if self.require_semantic_state:
                raise ValueError("Native PPO rollout requires semantic_state v8 for every transition.")
            semantic_numeric = torch.zeros(
                (self.num_envs, self.semantic_numeric_dim),
                dtype=torch.float32,
                device=self.device,
            )
            semantic_champion_ids = torch.zeros(
                (self.num_envs, self.semantic_entity_slots),
                dtype=torch.long,
                device=self.device,
            )
            semantic_trait_ids = torch.zeros(
                (self.num_envs, self.semantic_entity_slots, SEMANTIC_TRAIT_SLOTS),
                dtype=torch.long,
                device=self.device,
            )
        else:
            if not isinstance(semantic_state, dict):
                raise TypeError("semantic_state must be a mapping")
            semantic_numeric = self._to_tensor(semantic_state.get("numeric"), dtype=torch.float32)
            semantic_champion_ids = self._to_tensor(semantic_state.get("champion_ids"), dtype=torch.long)
            if tuple(semantic_numeric.shape) != (self.num_envs, self.semantic_numeric_dim):
                raise ValueError("semantic numeric batch has an incompatible shape")
            if tuple(semantic_champion_ids.shape) != (self.num_envs, self.semantic_entity_slots):
                raise ValueError("semantic champion ID batch has an incompatible shape")
            if not torch.isfinite(semantic_numeric).all():
                raise ValueError("semantic numeric batch contains NaN or infinity")
            if semantic_champion_ids.numel() and (semantic_champion_ids < 0).any():
                raise ValueError("semantic champion IDs must be non-negative")
            item_state = semantic_state.get("items")
            if not isinstance(item_state, Mapping):
                raise ValueError("semantic item/anvil tensors are required for native rollout rows")
            semantic_trait_ids = self._to_tensor(item_state.get("trait_ids"), dtype=torch.long)
            if tuple(semantic_trait_ids.shape) != (self.num_envs, self.semantic_entity_slots, SEMANTIC_TRAIT_SLOTS):
                raise ValueError("semantic trait IDs have an incompatible shape")

        self.semantic_numeric[self.ptr].copy_(semantic_numeric)
        self.semantic_champion_ids[self.ptr].copy_(semantic_champion_ids)
        self.semantic_trait_ids[self.ptr].copy_(semantic_trait_ids)

        if native_metadata_present:
            if not isinstance(native_metadata, Mapping):
                raise TypeError("native_metadata must be a mapping.")
            if (
                native_metadata.get("contract_id") != "tft.native-rollout-transition"
                or native_metadata.get("contract_version") != 2
            ):
                raise ValueError("Unsupported native rollout transition contract.")
            decision_identities = native_metadata.get("decision_identities")
            decision_hashes = native_metadata.get("decision_hashes")
            decision_entity_identity = native_metadata.get("decision_entity_identity")
            next_identities = native_metadata.get("next_identities")
            next_hashes = native_metadata.get("next_hashes")
            next_entity_identity = native_metadata.get("next_entity_identity")
            action_contexts = native_metadata.get("action_contexts")
            next_snapshots = native_metadata.get("next_snapshots")
            if self.num_envs % PLAYERS_PER_LOBBY != 0:
                raise ValueError("Native rollout agents must be grouped in complete eight-player lobbies.")
            lobby_count = self.num_envs // PLAYERS_PER_LOBBY
            for name, metadata_rows in (
                ("decision_identities", decision_identities),
                ("decision_hashes", decision_hashes),
                ("decision_entity_identity", decision_entity_identity),
                ("next_identities", next_identities),
                ("next_hashes", next_hashes),
                ("next_entity_identity", next_entity_identity),
            ):
                if (
                    not isinstance(metadata_rows, Sequence)
                    or isinstance(metadata_rows, (str, bytes))
                    or len(metadata_rows) != self.num_envs
                ):
                    raise ValueError(f"Native rollout {name} must contain one compact row per agent.")
            for name, contract_id, contract_hash in (
                ("decision", native_metadata.get("decision_contract_id"), native_metadata.get("decision_contract_hash")),
                ("next", native_metadata.get("next_contract_id"), native_metadata.get("next_contract_hash")),
            ):
                if (
                    contract_id != "tft.ppo.semantic-native-state.v8"
                    or not isinstance(contract_hash, str)
                    or len(contract_hash) != 64
                    or any(character not in "0123456789abcdef" for character in contract_hash.lower())
                ):
                    raise ValueError(f"Native rollout {name} semantic contract is invalid.")
            if (
                not isinstance(decision_identities[0], Mapping)
                or not isinstance(next_identities[0], Mapping)
                or not isinstance(decision_entity_identity[0], Mapping)
                or not isinstance(next_entity_identity[0], Mapping)
                or not isinstance(decision_hashes[0], str)
                or not isinstance(next_hashes[0], str)
                or len(decision_hashes[0]) != 64
                or len(next_hashes[0]) != 64
            ):
                raise ValueError("Native rollout compact identity/hash samples are invalid.")
            if (
                not isinstance(action_contexts, Sequence)
                or isinstance(action_contexts, (str, bytes))
                or len(action_contexts) != lobby_count
                or not isinstance(next_snapshots, Sequence)
                or isinstance(next_snapshots, (str, bytes))
                or len(next_snapshots) != lobby_count
            ):
                raise ValueError("Native rollout sidecar must contain one action/next-snapshot row per lobby.")
            # The NativeDecisionBatch producer versions every lobby row
            # under one batch contract. Validate one representative row here;
            # per-lobby/per-player event reconstruction remains native.
            action_context = action_contexts[0]
            next_snapshot = next_snapshots[0]
            if (
                not isinstance(action_context, Mapping)
                or action_context.get("contract_id") != "tft.engine.action-context"
                or action_context.get("contract_version") != 1
            ):
                raise ValueError("Native rollout action context has an unsupported contract.")
            traces = action_context.get("action_traces", action_context.get("action_trace"))
            outcomes = action_context.get("action_outcome_events")
            temporal_events = action_context.get("temporal_events")
            if (
                not isinstance(traces, Sequence) or isinstance(traces, (str, bytes)) or len(traces) != PLAYERS_PER_LOBBY
                or not isinstance(outcomes, Sequence) or isinstance(outcomes, (str, bytes)) or len(outcomes) != PLAYERS_PER_LOBBY
                or not isinstance(temporal_events, Sequence) or isinstance(temporal_events, (str, bytes))
            ):
                raise ValueError("Native rollout action context is incomplete.")
            next_identity = next_identities[0]
            if not isinstance(next_identity, Mapping):
                raise TypeError("Native rollout next identity must be a mapping.")
            if isinstance(next_snapshot, Mapping):
                if next_snapshot.get("native_state_snapshot") is None:
                    raise ValueError("Native rollout next snapshot has no pinned native owner.")
                snapshot_engine_id = next_snapshot.get("engine_instance_id")
                snapshot_episode_id = next_snapshot.get("episode_id")
                snapshot_sequence = next_snapshot.get("decision_sequence")
            else:
                # The normal production path retains a typed NativeDecisionContext,
                # not a Python-expanded snapshot mapping or its PPO batch owner.
                snapshot_engine_id = getattr(next_snapshot, "engine_instance_id", None)
                snapshot_episode_id = getattr(next_snapshot, "episode_id", None)
                snapshot_sequence = getattr(next_snapshot, "snapshot_sequence", None)
                if getattr(next_snapshot, "player_count", None) != PLAYERS_PER_LOBBY:
                    raise ValueError("Native rollout next context must describe eight players.")
            if (
                snapshot_engine_id != next_identity.get("engine_instance_id")
                or snapshot_episode_id != next_identity.get("episode_id")
                or (
                    snapshot_sequence is not None
                    and snapshot_sequence != next_identity.get("decision_sequence")
                )
            ):
                raise ValueError("Native rollout next context does not match its PPO identity.")
        if self.ptr > 0 and (self._native_metadata_records[0] is not None) != native_metadata_present:
            raise ValueError("O rollout não pode misturar transições com e sem metadata nativa.")

        if native_metadata_present:
            # Native batches and their handles are immutable/owner-pinned.
            # Retain one lobby-level reference instead of expanding/copying
            # eight player mappings or deep-copying snapshot payloads.
            self._native_metadata_records[self.ptr] = native_metadata

        # ============================================================
        # SALVAR
        # ============================================================

        self.obs[self.ptr].copy_(obs)
        self.actions[self.ptr].copy_(actions)
        self.logprobs[self.ptr].copy_(logprobs)
        self.rewards[self.ptr].copy_(rewards)
        self.dones[self.ptr].copy_(dones)
        self.values[self.ptr].copy_(values)

        # ============================================================
        # MÁSCARAS
        # ============================================================

        if masks_dict is None:
            masks_dict = {}

        packed_masks = getattr(masks_dict, "packed_tensor", None)
        if packed_masks is not None:
            # NativePPOInputBatch exposes the exact packed carrier produced by
            # C++. Copy the whole row once instead of materializing/converting
            # twelve named views and issuing twelve segment copies per step.
            packed_layout = getattr(masks_dict, "packed_shapes", None)
            expected_layout = tuple(self._mask_shapes.items())
            if packed_layout != expected_layout:
                raise ValueError("Packed action-mask layout does not match the Rollout contract.")
            packed_masks = self._to_tensor(packed_masks, dtype=torch.bool)
            expected_shape = (self.num_envs, self._mask_buffer.shape[-1])
            if (
                packed_masks.dtype != torch.bool
                or tuple(packed_masks.shape) != expected_shape
                or not packed_masks.is_contiguous()
            ):
                raise ValueError(
                    f"Packed action masks must be contiguous bool {expected_shape}; "
                    f"received {packed_masks.dtype} {tuple(packed_masks.shape)}."
                )
            self._mask_buffer[self.ptr].copy_(packed_masks)
        else:
            # Structured mappings remain only as a compatibility/test adapter;
            # production NativePPOInputBatch always takes the packed branch.
            prepared_masks = {}
            new_mask_shapes = {}
            for key, mask_tensor in masks_dict.items():
                mask_tensor = self._to_tensor(mask_tensor, dtype=torch.bool)
                if mask_tensor.ndim < 2 or mask_tensor.shape[0] != self.num_envs:
                    raise ValueError(
                        f"Máscara '{key}' inválida: esperado primeiro eixo "
                        f"com {self.num_envs} agentes, recebido={tuple(mask_tensor.shape)}"
                    )

                mask_shape = tuple(mask_tensor.shape[1:])
                if key in self._mask_shapes and self._mask_shapes[key] != mask_shape:
                    raise ValueError(
                        f"Shape inválido para máscara '{key}': "
                        f"recebido={mask_shape}, esperado={self._mask_shapes[key]}"
                    )
                if key not in self._mask_shapes:
                    new_mask_shapes[key] = mask_shape
                prepared_masks[key] = mask_tensor

            # Dynamic/fallback callers register all new names in one reallocation.
            self._register_masks(new_mask_shapes)
            for key, mask_tensor in prepared_masks.items():
                mask_shape = self._mask_shapes[key]
                offset, width = self._mask_offsets[key]
                self._mask_buffer[self.ptr, :, offset:offset + width].view(
                    self.num_envs, *mask_shape
                ).copy_(mask_tensor)

        # ============================================================
        # PRÓXIMO PASSO
        # ============================================================

        self.ptr += 1

    @property
    def native_metadata_records(self):
        """Compact, owner-pinned transition sidecars; intentionally not deep-copied."""
        return tuple(self._native_metadata_records[:self.ptr])

    def get_transition_metadata(self, step_index, env_index):
        """Recover audit provenance without expanding native lobby rows per player."""
        if not 0 <= step_index < self.ptr:
            raise IndexError("step_index is outside the populated rollout")
        if not 0 <= env_index < self.num_envs:
            raise IndexError("env_index is outside the rollout")
        native = self._native_metadata_records[step_index]
        if native is not None:
            lobby_index = env_index // PLAYERS_PER_LOBBY
            player_index = env_index % PLAYERS_PER_LOBBY
            return {
                "native_metadata": native,
                "lobby_index": lobby_index,
                "player_index": player_index,
                "decision_identity": native["decision_identities"][env_index],
                "decision_hash": native["decision_hashes"][env_index],
                "decision_entity_identity": native["decision_entity_identity"][env_index],
                "next_identity": native["next_identities"][env_index],
                "next_hash": native["next_hashes"][env_index],
                "next_entity_identity": native["next_entity_identity"][env_index],
                "action_context": native["action_contexts"][lobby_index],
                "next_snapshot": native["next_snapshots"][lobby_index],
            }
    # =================================================================
    # TENSOR HELPER
    # =================================================================

    def _to_tensor(
        self,
        value,
        dtype
    ):
        """
        Converte numpy/list/tensor para tensor no device correto.
        """

        if isinstance(value, torch.Tensor):

            return value.to(
                device=self.device,
                dtype=dtype
            )

        return torch.as_tensor(
            value,
            dtype=dtype,
            device=self.device
        )

    # =================================================================
    # VALIDATE
    # =================================================================

    def _validate_step_shapes(
        self,
        obs,
        actions,
        logprobs,
        rewards,
        dones,
        values
    ):
        """
        Garante que todos os agentes estejam sincronizados.

        Isso ajuda bastante a detectar problemas quando o lobby
        possuir jogadores eliminados.
        """

        expected_obs = (
            self.num_envs,
            self.obs_dim
        )

        expected_actions = (
            self.num_envs,
            self.action_dim
        )

        expected_vector = (
            self.num_envs,
        )

        if tuple(obs.shape) != expected_obs:

            raise ValueError(
                f"obs com shape inválido: "
                f"{tuple(obs.shape)} != {expected_obs}"
            )

        if tuple(actions.shape) != expected_actions:

            raise ValueError(
                f"actions com shape inválido: "
                f"{tuple(actions.shape)} != {expected_actions}"
            )

        if tuple(logprobs.shape) != expected_vector:

            raise ValueError(
                f"logprobs com shape inválido: "
                f"{tuple(logprobs.shape)} != {expected_vector}"
            )

        if tuple(rewards.shape) != expected_vector:

            raise ValueError(
                f"rewards com shape inválido: "
                f"{tuple(rewards.shape)} != {expected_vector}"
            )

        if tuple(dones.shape) != expected_vector:

            raise ValueError(
                f"dones com shape inválido: "
                f"{tuple(dones.shape)} != {expected_vector}"
            )

        if tuple(values.shape) != expected_vector:

            raise ValueError(
                f"values com shape inválido: "
                f"{tuple(values.shape)} != {expected_vector}"
            )

    # =================================================================
    # GAE
    # =================================================================

    def compute_returns_and_advantages(
        self,
        next_value,
        next_done,
        gamma=0.99,
        gae_lambda=0.95,
        next_state_valid=None,
    ):
        """
        Calcula GAE separadamente para cada agente.

        ==============================================================
        SELF-PLAY
        ==============================================================

        `num_envs` pode representar:

            lobby_count × 8

        Cada índice é tratado independentemente.

        Exemplo:

            agent 0 -> morreu
            agent 1 -> vivo
            agent 2 -> vivo

        O done do agent 0 não interfere nos demais.

        ==============================================================
        """

        with torch.no_grad():

            # --------------------------------------------------------
            # Converter entradas
            # --------------------------------------------------------

            next_value = self._to_tensor(
                next_value,
                dtype=torch.float32
            ).reshape(self.num_envs)

            next_done = self._to_tensor(
                next_done,
                dtype=torch.float32
            ).reshape(self.num_envs)
            if next_state_valid is None:
                next_state_valid = torch.ones(
                    self.num_envs, dtype=torch.bool, device=self.device
                )
            else:
                next_state_valid = self._to_tensor(
                    next_state_valid, dtype=torch.bool
                ).reshape(self.num_envs)

            # --------------------------------------------------------
            # GAE atual de cada agente
            # --------------------------------------------------------

            gae = torch.zeros(
                self.num_envs,
                dtype=torch.float32,
                device=self.device
            )

            # --------------------------------------------------------
            # Backward pass
            # --------------------------------------------------------

            for t in range(
                self.num_steps - 1,
                -1,
                -1
            ):

                if t == self.num_steps - 1:

                    # Depois do último passo coletado
                    next_non_terminal = (
                        1.0 - next_done
                    )

                    next_values = next_value

                else:

                    # ------------------------------------------------
                    # O done produzido pela ação t determina se
                    # podemos utilizar V(s[t+1]).
                    # ------------------------------------------------

                    next_non_terminal = (
                        1.0 - self.dones[t]
                    )

                    next_values = (
                        self.values[t + 1]
                    )

                # Trajectory integrity controls TD/GAE. Optimizer eligibility
                # is independent: a trustworthy row may carry temporal credit
                # without entering a PPO minibatch.
                trajectory_valid_t = self.trajectory_valid[t]
                if t == self.num_steps - 1:
                    next_state_is_valid = next_state_valid
                else:
                    next_state_is_valid = self.trajectory_valid[t + 1]

                bootstrap_mask = (
                    next_non_terminal * next_state_is_valid.to(dtype=torch.float32)
                )
                delta = (
                    self.rewards[t]
                    + gamma * next_values * bootstrap_mask
                    - self.values[t]
                )
                gae = trajectory_valid_t.to(dtype=torch.float32) * (
                    delta + gamma * gae_lambda * bootstrap_mask * gae
                )

                self.advantages[t] = gae

            # ========================================================
            # RETURNS
            # ========================================================

            self.returns = (
                self.advantages
                + self.values
            )

    # =================================================================
    # NORMALIZE ADVANTAGES
    # =================================================================

    def normalize_advantages(self, eps=1e-8):
        """
        Normaliza vantagens somente das transições válidas.
        As transições inválidas não participam da média/desvio.
        """
        if self.ptr <= 0:
            return

        valid_mask = self.optimization_valid[:self.ptr]

        if not valid_mask.any():
            return

        valid_advantages = self.advantages[:self.ptr][valid_mask]

        mean = valid_advantages.mean()
        std = valid_advantages.std(unbiased=False)

        normalized = (
            valid_advantages - mean
        ) / (
            std + eps
        )

        self.advantages[:self.ptr][valid_mask] = normalized

    # =================================================================
    # BATCHES
    # =================================================================

    def get_batches(
        self,
        batch_size,
        normalize_advantages=False,
    ):
        """
        Gera mini-lotes contendo exclusivamente transições válidas.

        Native provenance remains available through native_metadata_records
        and get_transition_metadata(); minibatches carry only PPO tensors.
        """

        if self.ptr <= 0:
            raise RuntimeError(
                "Não é possível gerar batches: RolloutBuffer está vazio."
            )

        steps = self.ptr
        total_transitions = steps * self.num_envs

        # 🔎 Seleciona apenas experiências válidas.
        valid_indices = torch.nonzero(
            self.optimization_valid[:steps].reshape(-1),
            as_tuple=False,
        ).squeeze(-1)

        if valid_indices.numel() == 0:
            return

        # 🎲 Embaralha somente os índices válidos.
        indices = valid_indices[
            torch.randperm(
                valid_indices.numel(),
                device=self.device,
            )
        ]

        flat_obs = self.obs[:steps].reshape(
            total_transitions, self.obs_dim
        )

        flat_actions = self.actions[:steps].reshape(
            total_transitions, self.action_dim
        )

        flat_logprobs = self.logprobs[:steps].reshape(
            total_transitions
        )

        flat_advantages = self.advantages[:steps].reshape(
            total_transitions
        )

        flat_returns = self.returns[:steps].reshape(
            total_transitions
        )

        flat_values = self.values[:steps].reshape(
            total_transitions
        )
        flat_semantic_numeric = self.semantic_numeric[:steps].reshape(
            total_transitions, self.semantic_numeric_dim
        )
        flat_semantic_champion_ids = self.semantic_champion_ids[:steps].reshape(
            total_transitions, self.semantic_entity_slots
        )
        flat_semantic_trait_ids = self.semantic_trait_ids[:steps].reshape(
            total_transitions, self.semantic_entity_slots, SEMANTIC_TRAIT_SLOTS
        )

        flat_mask_buffer = self._mask_buffer[:steps].reshape(
            total_transitions, self._mask_buffer.shape[-1]
        )

        # 📦 Cria mini-lotes apenas com os índices válidos.
        for start in range(0, indices.numel(), batch_size):
            batch_idx = indices[start:start + batch_size]

            batch_advantages = flat_advantages[batch_idx]

            if normalize_advantages:
                batch_advantages = (
                    batch_advantages - batch_advantages.mean()
                ) / (
                    batch_advantages.std(unbiased=False) + 1e-8
                )

            semantic_numeric_batch = flat_semantic_numeric[batch_idx]
            semantic_batch = {
                "numeric": semantic_numeric_batch,
                "items": semantic_item_state_tensors(
                    semantic_numeric_batch,
                    trait_ids=flat_semantic_trait_ids[batch_idx],
                ),
                "champion_ids": flat_semantic_champion_ids[batch_idx],
            }
            # Advanced indexing gathers the packed carrier exactly once.
            # Each named policy mask below is a reshape/slice view of that
            # minibatch allocation, not another independent tensor copy.
            packed_mask_batch = flat_mask_buffer[batch_idx]
            mask_batch = {
                name: packed_mask_batch[:, offset:offset + width].view(
                    batch_idx.numel(), *self._mask_shapes[name]
                )
                for name, (offset, width) in self._mask_offsets.items()
            }
            yield {
                "obs": flat_obs[batch_idx],
                "actions": flat_actions[batch_idx],
                "logprobs": flat_logprobs[batch_idx],
                "advantages": batch_advantages,
                "returns": flat_returns[batch_idx],
                "values": flat_values[batch_idx],
                "semantic_state": semantic_batch,
                "masks": mask_batch,
            }

    # =================================================================
    # READY
    # =================================================================

    def is_full(self):
        """Indica se o rollout atingiu num_steps."""

        return self.ptr >= self.num_steps

    # =================================================================
    # SIZE
    # =================================================================

    def size(self):
        """
        Retorna o número de transições armazenadas.
        """

        return self.ptr * self.num_envs

    # =================================================================
    # RESET
    # =================================================================

    def reset(self):
        """
        Limpa o rollout atual.

        Os tensores são reutilizados para evitar alocações
        desnecessárias a cada rollout.
        """

        for index in range(self.ptr):
            self._native_metadata_records[index] = None
        self.ptr = 0

        # ------------------------------------------------------------
        # Não precisamos zerar todos os tensores aqui.
        #
        # O próximo rollout sobrescreverá as posições utilizadas.
        # ------------------------------------------------------------

    # =================================================================
    # DEBUG
    # =================================================================

    def debug_info(self):
        """
        Informações úteis para verificar o self-play.
        """

        return {
            "num_steps": self.num_steps,
            "trajectory_valid_count": int(self.trajectory_valid[:self.ptr].sum().item()),
            "optimization_valid_count": int(self.optimization_valid[:self.ptr].sum().item()),
            "num_agents": self.num_envs,
            "total_transitions": self.size(),
            "obs_dim": self.obs_dim,
            "action_dim": self.action_dim,
            "semantic_numeric_dim": self.semantic_numeric_dim,
            "semantic_entity_slots": self.semantic_entity_slots,
            "ptr": self.ptr,
            "full": self.is_full(),
            "mask_names": list(self.masks.keys()),
        }