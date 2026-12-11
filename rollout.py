from collections.abc import Mapping, Sequence
from math import prod

import torch

from engine_contracts import PLAYERS_PER_LOBBY
from action_contract import MASK_SHAPES

from semantic_observation import (
    SEMANTIC_NUMERIC_DIM, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS,
    SEMANTIC_STATE_CONTRACT_ID, semantic_item_state_tensors,
)
from hierarchical_rollout_contract import (
    HIERARCHICAL_ROLLOUT_CONTRACT_ID,
    HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
    STRATEGY_CHOICES,
    UNKNOWN_STRATEGY,
    UNKNOWN_PLAN_VERSION,
    UNKNOWN_TARGET_LEVEL,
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
        recurrent_hidden_size=512,
    ):
        self.device = torch.device(device)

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

        if isinstance(obs_dim, bool) or int(obs_dim) != 1 or obs_dim != 1:
            raise ValueError("Native PPO RolloutBuffer observations must use the [batch, 1] carrier.")
        self.obs_dim = 1
        self.action_dim = int(action_dim)
        self.recurrent_hidden_size = int(recurrent_hidden_size)
        if self.recurrent_hidden_size <= 0:
            raise ValueError("recurrent_hidden_size must be > 0")
        self.semantic_numeric_dim = SEMANTIC_NUMERIC_DIM
        self.semantic_entity_slots = SEMANTIC_ENTITY_SLOTS

        self.total_transitions = (
            self.num_steps * self.num_envs
        )

        self.ptr = 0
        self._recurrent_chunk_cache = {}
        # Native transitions retain one lobby-level sidecar with pinned C++
        # owners; no per-player snapshot dictionaries or deepcopy are created.
        self._native_metadata_records = [None for _ in range(self.num_steps)]
        # Source action event IDs map to the exact PPO row that produced them.
        self._temporal_source_indices = {}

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
            (self.num_steps, self.num_envs), dtype=torch.float32, device=self.device
        )
        # Detached pre-decision state for exact recurrent PPO replay.
        self.recurrent_states = torch.zeros(
            (self.num_steps, self.num_envs, self.recurrent_hidden_size), dtype=torch.float32, device=self.device
        )
        self.episode_starts = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.bool, device=self.device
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

        # Hierarchical decisions are sparse strategic events attached to the
        # ordinary per-player action timeline. Strategy masks/log-probabilities
        # are populated only at strategic decision rows; active strategy and
        # composition-plan context are retained on every action row.
        self.strategy_actions = torch.full(
            (self.num_steps, self.num_envs), UNKNOWN_STRATEGY,
            dtype=torch.long, device=self.device,
        )
        self.strategy_logprobs = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.float32, device=self.device
        )
        self.strategy_masks = torch.zeros(
            (self.num_steps, self.num_envs, len(STRATEGY_CHOICES)),
            dtype=torch.bool, device=self.device,
        )
        self.strategy_decision_valid = torch.zeros_like(self.trajectory_valid)
        self.active_strategies = torch.full_like(
            self.strategy_actions, UNKNOWN_STRATEGY
        )
        self.composition_plan_versions = torch.full(
            (self.num_steps, self.num_envs), UNKNOWN_PLAN_VERSION,
            dtype=torch.long, device=self.device,
        )
        self.target_levels = torch.full(
            (self.num_steps, self.num_envs), UNKNOWN_TARGET_LEVEL,
            dtype=torch.long, device=self.device,
        )
        self.plan_transition = torch.zeros_like(self.trajectory_valid)
        self.strategy_transition = torch.zeros_like(self.trajectory_valid)
        self.strategy_advantages = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.float32, device=self.device
        )
        self.strategy_returns = torch.zeros_like(self.strategy_advantages)
        self.composition_plan_identities = [
            [None for _ in range(self.num_envs)] for _ in range(self.num_steps)
        ]
        self._hierarchical_metadata_present = None

        # ============================================================
        # PACKED ACTION MASKS
        # ============================================================
        # Keep every action mask in one bool carrier. Named masks are views
        # over this storage and are materialized only as lightweight views
        # when the policy/minibatch interface requests them.
        self._mask_shapes = {
            name: tuple(shape) for name, shape in MASK_SHAPES.items()
        }
        self._mask_offsets = {}
        mask_width = 0
        for name, shape in self._mask_shapes.items():
            width = prod(shape)
            self._mask_offsets[name] = (mask_width, width)
            mask_width += width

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
        semantic_state=None,
        trajectory_valid=None,
        optimization_valid=None,
        native_metadata=None,
        semantic_state_finite_validated=False,
        recurrent_state=None,
        episode_start=None,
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
        self._recurrent_chunk_cache.clear()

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
        if semantic_state_finite_validated and not native_metadata_present:
            raise ValueError(
                "Only native transition carriers may reuse prior semantic finiteness validation."
            )

        if (
            not isinstance(semantic_state, Mapping)
            or semantic_state.get("contract_id") != SEMANTIC_STATE_CONTRACT_ID
        ):
            raise ValueError("Native PPO rollout requires the semantic-state v9 contract.")
        semantic_numeric = self._to_tensor(semantic_state.get("numeric"), dtype=torch.float32)
        semantic_champion_ids = self._to_tensor(semantic_state.get("champion_ids"), dtype=torch.long)
        if tuple(semantic_numeric.shape) != (self.num_envs, self.semantic_numeric_dim):
            raise ValueError("semantic numeric batch has an incompatible shape")
        if tuple(semantic_champion_ids.shape) != (self.num_envs, self.semantic_entity_slots):
            raise ValueError("semantic champion ID batch has an incompatible shape")
        if not semantic_state_finite_validated and not torch.isfinite(semantic_numeric).all():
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
                or native_metadata.get("contract_version") != 3
            ):
                raise ValueError("Unsupported native rollout transition contract.")
            if (
                native_metadata.get("decision_contract_id") != semantic_state.get("contract_id")
                or native_metadata.get("decision_contract_hash") != semantic_state.get("contract_hash")
            ):
                raise ValueError("Native rollout decision contract does not match its semantic-state carrier.")
            decision_identities = native_metadata.get("decision_identities")
            decision_hashes = native_metadata.get("decision_hashes")
            decision_entity_identity = native_metadata.get("decision_entity_identity")
            next_identities = native_metadata.get("next_identities")
            next_hashes = native_metadata.get("next_hashes")
            next_entity_identity = native_metadata.get("next_entity_identity")
            action_contexts = native_metadata.get("action_contexts")
            next_context_identities = native_metadata.get("next_context_identities")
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
                    contract_id != "tft.ppo.semantic-native-state.v9"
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
                isinstance(action_contexts, (str, bytes))
                or not hasattr(action_contexts, "__len__")
                or not hasattr(action_contexts, "__getitem__")
                or len(action_contexts) != lobby_count
                or isinstance(next_context_identities, (str, bytes))
                or not hasattr(next_context_identities, "__len__")
                or not hasattr(next_context_identities, "__getitem__")
                or len(next_context_identities) != lobby_count
            ):
                raise ValueError("Native rollout sidecar must contain one action/next-identity row per lobby.")
            # Event provenance remains in the native carrier; Python validates the batch contract once.
            # C++ validates all flattened event buffers and per-lobby offsets.
            if not callable(getattr(action_contexts, "validate_for_rollout", None)):
                raise TypeError("Native rollout requires the typed C++ event carrier.")
            action_contexts.validate_for_rollout()
            next_identity = next_identities[0]
            next_context_identity = next_context_identities[0]
            if not isinstance(next_identity, Mapping):
                raise TypeError("Native rollout next identity must be a mapping.")
            # The indexed carrier contains only compact immutable identity;
            # it does not materialize or retain the full audit snapshot.
            if not all(hasattr(next_context_identity, field) for field in (
                "engine_instance_id", "episode_id", "snapshot_sequence", "player_count"
            )):
                raise TypeError("Native rollout next decision identity is incomplete.")
            if next_context_identity.player_count != PLAYERS_PER_LOBBY:
                raise ValueError("Native rollout next decision identity must describe eight players.")
            if (
                next_context_identity.engine_instance_id != next_identity.get("engine_instance_id")
                or next_context_identity.episode_id != next_identity.get("episode_id")
                or next_context_identity.snapshot_sequence != next_identity.get("decision_sequence")
            ):
                raise ValueError("Native rollout next decision identity does not match its PPO identity.")
        if self.ptr > 0 and (self._native_metadata_records[0] is not None) != native_metadata_present:
            raise ValueError("O rollout não pode misturar transições com e sem metadata nativa.")

        if native_metadata_present:
            # Keep compact immutable provenance only. Per-player identity/hash rows
            # and the indexed action sidecar correlate the transition without
            # retaining a full next-state AuditSnapshot.
            # The native producer already supplies the compact rollout-only
            # context (no masks or full snapshot). Retain its immutable payload
            # objects directly; rebuilding one Python dict per lobby duplicates
            # keys/references without adding validation or provenance.
            # Retain the indexed native carrier directly. It owns only compact
            # records, avoiding a Python tuple and any full-batch snapshot pin.
            retained_action_contexts = action_contexts
            self._native_metadata_records[self.ptr] = {
                "contract_id": native_metadata["contract_id"],
                "contract_version": native_metadata["contract_version"],
                "decision_identities": decision_identities,
                "decision_hashes": decision_hashes,
                "decision_entity_identity": decision_entity_identity,
                "decision_contract_id": native_metadata["decision_contract_id"],
                "decision_contract_hash": native_metadata["decision_contract_hash"],
                "action_contexts": retained_action_contexts,
                "next_identities": next_identities,
                "next_hashes": next_hashes,
                "next_entity_identity": next_entity_identity,
                "next_contract_id": native_metadata["next_contract_id"],
                "next_contract_hash": native_metadata["next_contract_hash"],
                "action_contract_id": native_metadata.get("action_contract_id"),
                "action_contract_version": native_metadata.get("action_contract_version"),
                "action_contract_hash": native_metadata.get("action_contract_hash"),
                "mask_contract_id": native_metadata.get("mask_contract_id"),
                "mask_contract_version": native_metadata.get("mask_contract_version"),
                "mask_contract_hash": native_metadata.get("mask_contract_hash"),
            }

        # ============================================================
        # SALVAR
        # ============================================================

        self.obs[self.ptr].copy_(obs)
        self.actions[self.ptr].copy_(actions)
        self.logprobs[self.ptr].copy_(logprobs)
        self.rewards[self.ptr].copy_(rewards)
        self.dones[self.ptr].copy_(dones)
        self.values[self.ptr].copy_(values)
        if recurrent_state is None:
            recurrent_state = torch.zeros(
                (self.num_envs, self.recurrent_hidden_size), dtype=torch.float32, device=self.device
            )
        recurrent_state = self._to_tensor(recurrent_state, dtype=torch.float32)
        if tuple(recurrent_state.shape) != (self.num_envs, self.recurrent_hidden_size):
            raise ValueError(f"Recurrent state must have shape [num_agents, {self.recurrent_hidden_size}]")
        self.recurrent_states[self.ptr].copy_(recurrent_state)
        if episode_start is None:
            episode_start = torch.zeros(self.num_envs, dtype=torch.bool, device=self.device)
        episode_start = self._to_tensor(episode_start, dtype=torch.bool)
        if tuple(episode_start.shape) != (self.num_envs,):
            raise ValueError("episode_start must have shape [num_agents]")
        self.episode_starts[self.ptr].copy_(episode_start)

        # ============================================================
        # MÁSCARAS
        # ============================================================

        packed_masks = getattr(masks_dict, "packed_tensor", None)
        if packed_masks is None:
            raise TypeError(
                "RolloutBuffer requires the packed native action-mask carrier; "
                "structured mask mappings are not a production input."
            )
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

        # ============================================================
        # PRÓXIMO PASSO
        # ============================================================

        self.ptr += 1

    def register_temporal_source(self, step_index, env_index, event_id):
        """Bind a native action event to its original [rollout step, agent] row."""
        if not 0 <= step_index < self.ptr:
            raise IndexError("temporal source step is outside the populated rollout")
        if not 0 <= env_index < self.num_envs:
            raise IndexError("temporal source agent is outside the rollout")
        if not isinstance(event_id, str) or not event_id.strip():
            raise ValueError("temporal source event_id must be a non-empty string")
        locator = (int(step_index), int(env_index))
        previous = self._temporal_source_indices.get(event_id)
        if previous is not None and previous != locator:
            raise ValueError("native temporal source event is already bound to another PPO transition")
        self._temporal_source_indices[event_id] = locator

    def resolve_temporal_source(self, event_id):
        """Return the original PPO row for a source event, or None if not retained."""
        return self._temporal_source_indices.get(event_id)

    def adjust_reward(self, step_index, env_index, delta):
        """Adjust one populated PPO reward row before GAE/optimization."""
        import math

        if isinstance(step_index, bool) or not isinstance(step_index, int) or not 0 <= step_index < self.ptr:
            raise IndexError("reward adjustment step is outside the populated rollout")
        if isinstance(env_index, bool) or not isinstance(env_index, int) or not 0 <= env_index < self.num_envs:
            raise IndexError("reward adjustment agent is outside the rollout")
        if isinstance(delta, bool) or not isinstance(delta, (int, float)) or not math.isfinite(float(delta)):
            raise ValueError("reward adjustment delta must be finite")
        updated = self.rewards[step_index, env_index] + float(delta)
        if not bool(torch.isfinite(updated)):
            raise ValueError("reward adjustment would produce a non-finite PPO reward")
        self.rewards[step_index, env_index] = updated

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

            torch.add(self.advantages, self.values, out=self.returns)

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

    def optimization_indices(self):
        """Return the flat eligible-transition indices for the current rollout."""
        if self.ptr <= 0:
            raise RuntimeError(
                "Não é possível gerar batches: RolloutBuffer está vazio."
            )
        return torch.nonzero(
            self.optimization_valid[:self.ptr].reshape(-1),
            as_tuple=False,
        ).squeeze(-1)

    def get_batches(
        self,
        batch_size,
        normalize_advantages=False,
        *,
        valid_indices=None,
    ):
        """
        Gera mini-lotes contendo exclusivamente transições válidas.

        Native provenance remains available through get_transition_metadata();
        minibatches carry only PPO tensors.
        """

        if self.ptr <= 0:
            raise RuntimeError(
                "Não é possível gerar batches: RolloutBuffer está vazio."
            )

        if batch_size <= 0:
            raise ValueError("batch_size deve ser > 0.")

        steps = self.ptr
        total_transitions = steps * self.num_envs

        # Resolve eligibility once per PPO update; each epoch still draws a
        # fresh permutation of this immutable index set.
        if valid_indices is None:
            valid_indices = self.optimization_indices()
        elif (
            not isinstance(valid_indices, torch.Tensor)
            or valid_indices.dtype != torch.long
            or valid_indices.device != torch.device(self.device)
            or valid_indices.ndim != 1
        ):
            raise TypeError("valid_indices must be a one-dimensional device-local int64 tensor.")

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
                "contract_id": SEMANTIC_STATE_CONTRACT_ID,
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
                "recurrent_state": self.recurrent_states[:steps].reshape(
                    total_transitions, self.recurrent_hidden_size
                )[batch_idx],
                "semantic_state": semantic_batch,
                "masks": mask_batch,
            }

    def get_recurrent_batches(self, batch_size, *, sequence_length=16):
        """Yield vectorized contiguous per-player chunks; shuffle chunks, never timesteps."""
        if self.ptr <= 0:
            raise RuntimeError("Não é possível gerar batches: RolloutBuffer está vazio.")
        if batch_size <= 0 or sequence_length <= 0:
            raise ValueError("batch_size e sequence_length devem ser > 0.")
        steps = self.ptr
        cache_key = (steps, int(sequence_length))
        descriptors = self._recurrent_chunk_cache.get(cache_key)
        if descriptors is None:
            grouped = {}
            for start in range(0, steps, sequence_length):
                length = min(sequence_length, steps - start)
                eligible_agents = torch.nonzero(
                    self.optimization_valid[start:start + length].any(dim=0),
                    as_tuple=False,
                ).squeeze(-1)
                if eligible_agents.numel() == 0:
                    continue
                grouped.setdefault(length, []).append((
                    eligible_agents,
                    torch.full_like(eligible_agents, start),
                ))
            descriptors = tuple(
                (length, torch.cat([entry[0] for entry in entries]),
                 torch.cat([entry[1] for entry in entries]))
                for length, entries in grouped.items()
            )
            self._recurrent_chunk_cache[cache_key] = descriptors

        for length, all_agents, all_starts in descriptors:
            chunk_count = all_agents.numel()
            order = torch.randperm(chunk_count, device=self.device)
            chunks_per_batch = max(1, batch_size // length)
            time_offsets = torch.arange(length, device=self.device).unsqueeze(1)
            for offset in range(0, chunk_count, chunks_per_batch):
                selected = order[offset:offset + chunks_per_batch]
                agents = all_agents.index_select(0, selected)
                starts = all_starts.index_select(0, selected)
                time_indices = starts.unsqueeze(0) + time_offsets
                agent_indices = agents.unsqueeze(0).expand(length, -1)

                def sequence_tensor(source):
                    return source[time_indices, agent_indices]

                semantic_numeric = sequence_tensor(self.semantic_numeric)
                trait_ids = sequence_tensor(self.semantic_trait_ids)
                flat_numeric = semantic_numeric.reshape(
                    length * agents.numel(), self.semantic_numeric_dim
                )
                flat_traits = trait_ids.reshape(
                    length * agents.numel(), self.semantic_entity_slots, SEMANTIC_TRAIT_SLOTS
                )
                semantic_items = semantic_item_state_tensors(flat_numeric, trait_ids=flat_traits)
                semantic = {
                    "contract_id": SEMANTIC_STATE_CONTRACT_ID,
                    "numeric": semantic_numeric,
                    "champion_ids": sequence_tensor(self.semantic_champion_ids),
                    "items": {
                        name: value.reshape(length, agents.numel(), *value.shape[1:])
                        for name, value in semantic_items.items()
                        if isinstance(value, torch.Tensor) and value.ndim > 0
                    },
                }
                packed = sequence_tensor(self._mask_buffer)
                masks = {
                    name: packed[..., mask_offset:mask_offset + width].view(
                        length, agents.numel(), *self._mask_shapes[name]
                    )
                    for name, (mask_offset, width) in self._mask_offsets.items()
                }
                yield {
                    "obs": sequence_tensor(self.obs),
                    "actions": sequence_tensor(self.actions),
                    "logprobs": sequence_tensor(self.logprobs),
                    "advantages": sequence_tensor(self.advantages),
                    "returns": sequence_tensor(self.returns),
                    "values": sequence_tensor(self.values),
                    "recurrent_state": self.recurrent_states[starts, agents],
                    "episode_start": sequence_tensor(self.episode_starts),
                    "loss_mask": sequence_tensor(self.optimization_valid),
                    "semantic_state": semantic,
                    "masks": masks,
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
        self._temporal_source_indices.clear()
        self._recurrent_chunk_cache.clear()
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